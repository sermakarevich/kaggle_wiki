# Home Credit - Credit Risk Model Stability (2024)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** credit_risk · **Prize:** $105,000 · **Teams:** 3,856

This competition required predicting credit risk while prioritizing model stability against macroeconomic shifts. Winning solutions utilized diverse ensembles of tree-based models and lightweight neural networks, focusing on independent feature engineering rather than aggressive hyperparameter tuning. The critical technical insight is aligning cross-validation strategies directly with the stability metric and rigorously preventing temporal data leakage.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [credit_risk](../../by_domain/credit_risk.md) · [2024](../../by_year/2024.md)
**Models:** [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_08](solutions/rank_08/solution.md)

This tabular credit risk prediction competition emphasized model stability and robustness against shifting macroeconomic trends and deliberate metric manipulations. Winning approaches prioritized highly diverse ensembles of tree-based models and lightweight neural networks, emphasizing independent feature engineering pipelines over aggressive hyperparameter tuning. Success heavily depended on aligning cross-validation schemes with the stability metric, strategically navigating temporal distribution hacks, and maximizing model diversity to mitigate overfitting.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jetakow-home-credit-2024-starter-notebook](notebooks/votes_01_jetakow-home-credit-2024-starter-notebook/home-credit-2024-starter-notebook.ipynb)
- [votes_02_greysky-home-credit-baseline](notebooks/votes_02_greysky-home-credit-baseline/home-credit-baseline.ipynb)
- [votes_03_hideyukizushi-home-aftersubmissionsopen-3-11-2024-lb-567](notebooks/votes_03_hideyukizushi-home-aftersubmissionsopen-3-11-2024-lb-567/home-aftersubmissionsopen-3-11-2024-lb-567.ipynb)
- [votes_04_pereradulina-credit-risk-prediction-with-lightgbm-and-catboost](notebooks/votes_04_pereradulina-credit-risk-prediction-with-lightgbm-and-catboost/credit-risk-prediction-with-lightgbm-and-catboost.ipynb)
- [votes_05_jonathanchan-votingclassifier-home-credit](notebooks/votes_05_jonathanchan-votingclassifier-home-credit/votingclassifier-home-credit.ipynb)
- [votes_06_batprem-home-credit-risk-mode-utility-scripts](notebooks/votes_06_batprem-home-credit-risk-mode-utility-scripts/home-credit-risk-mode-utility-scripts.ipynb)
- [votes_07_tritionalval-this-is-the-way](notebooks/votes_07_tritionalval-this-is-the-way/this-is-the-way.ipynb)
- [votes_08_hngbimnh-fork-of-this-is-the-way](notebooks/votes_08_hngbimnh-fork-of-this-is-the-way/fork-of-this-is-the-way.ipynb)
- [votes_09_ravi20076-homecredit-starter-inference-v1](notebooks/votes_09_ravi20076-homecredit-starter-inference-v1/homecredit-starter-inference-v1.ipynb)
- [votes_10_andreasbis-metric-hack-implementation](notebooks/votes_10_andreasbis-metric-hack-implementation/metric-hack-implementation.ipynb)

The community's top-voted notebooks focus on building robust, memory-efficient baselines for credit risk prediction, emphasizing temporal stability and leakage prevention. They consistently leverage Polars for fast data ingestion and aggregation, apply grouped cross-validation strategies, and train tree-based models like LightGBM and CatBoost. Final submissions are frequently refined through heuristic ensembling, threshold-based post-processing, and time-dependent score shifts to optimize stability metrics.
