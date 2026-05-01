# Riiid Answer Correctness Prediction (2020)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** education · **Prize:** $100,000 · **Teams:** 3,406

This competition required predicting user correctness based on sequential interaction histories, utilizing a tabular classification format. Top solutions combined advanced Transformer architectures, custom RNNs, and gradient boosting models, often employing hybrid ensembling. The most critical technical insight was the necessity of efficient sequence modeling, such as linear-complexity attention, coupled with strict user-based stratification to prevent data leakage and ensure generalization.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [education](../../by_domain/education.md) · [2020](../../by_year/2020.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_18](solutions/rank_18/solution.md)

This sequential prediction competition focused on forecasting user correctness from interaction histories, with top solutions leveraging advanced Transformer architectures, custom RNNs, and gradient boosting models. Winning approaches prioritized efficient sequence modeling (often via linear-complexity attention or custom blocks), rigorous data leakage prevention, and strategic feature engineering or raw sequence utilization. Validation strategies heavily emphasized user-based stratification to handle new-user generalization, while ensembling ranged from simple weighted averages to dynamic time-aware inference scheduling.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_rohanrao-tutorial-on-reading-large-datasets](notebooks/votes_01_rohanrao-tutorial-on-reading-large-datasets/tutorial-on-reading-large-datasets.ipynb)
- [votes_02_erikbruin-riiid-comprehensive-eda-baseline](notebooks/votes_02_erikbruin-riiid-comprehensive-eda-baseline/riiid-comprehensive-eda-baseline.ipynb)
- [votes_03_sohier-competition-api-detailed-introduction](notebooks/votes_03_sohier-competition-api-detailed-introduction/competition-api-detailed-introduction.ipynb)
- [votes_04_its7171-lgbm-with-loop-feature-engineering](notebooks/votes_04_its7171-lgbm-with-loop-feature-engineering/lgbm-with-loop-feature-engineering.ipynb)
- [votes_05_isaienkov-riiid-answer-correctness-prediction-eda-modeling](notebooks/votes_05_isaienkov-riiid-answer-correctness-prediction-eda-modeling/riiid-answer-correctness-prediction-eda-modeling.ipynb)
- [votes_06_ammarnassanalhajali-riiid-lgbm-bagging2-sakt-0-781](notebooks/votes_06_ammarnassanalhajali-riiid-lgbm-bagging2-sakt-0-781/riiid-lgbm-bagging2-sakt-0-781.ipynb)
- [votes_07_julianguo-fork-of-riiid-lgbm-bagging2-1-471152](notebooks/votes_07_julianguo-fork-of-riiid-lgbm-bagging2-1-471152/fork-of-riiid-lgbm-bagging2-1-471152.ipynb)
- [votes_08_ragnar123-riiid-model-lgbm](notebooks/votes_08_ragnar123-riiid-model-lgbm/riiid-model-lgbm.ipynb)
- [votes_09_markwijkhuizen-riiid-training-and-prediction-using-a-state](notebooks/votes_09_markwijkhuizen-riiid-training-and-prediction-using-a-state/riiid-training-and-prediction-using-a-state.ipynb)
- [votes_10_leadbest-sakt-riiid-lgbm-bagging2](notebooks/votes_10_leadbest-sakt-riiid-lgbm-bagging2/sakt-riiid-lgbm-bagging2.ipynb)

The community's top-voted notebooks primarily focus on efficient data ingestion, exploratory data analysis, and building robust baselines for the Riiid Answer Correctness Prediction competition. They heavily emphasize time-series-aware feature engineering, memory optimization techniques, and seamless integration with the competition's streaming API. Advanced approaches often combine gradient boosting models like LightGBM with deep learning architectures such as SAKT, leveraging hybrid ensembling for improved predictive performance.
