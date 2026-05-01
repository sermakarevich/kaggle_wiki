# Santander Customer Transaction Prediction (2019)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** banking · **Prize:** $65,000 · **Teams:** 8,751

This classification competition required predicting customer transactions using anonymized tabular banking data. Top solutions combined aggressive feature engineering, particularly cross-dataset frequency counts, with robust ensembles of tree-based and neural models. The most critical technical insight was the successful exploitation of distribution gaps and data leakage between the training and test sets.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [banking](../../by_domain/banking.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_29](solutions/rank_29/solution.md)
- [rank_xx_88926](solutions/rank_xx_88926/solution.md)

This competition centered on Santander Customer Transaction Prediction, where winning approaches heavily exploited distribution gaps between training and test sets, particularly through value uniqueness and synthetic test data leakage. Top solutions consistently combined aggressive feature engineering focused on cross-dataset frequency counts with ensembles of tree-based and neural models, augmented by pseudo-labeling and strategic data reshaping to maximize leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gpreda-santander-eda-and-prediction](notebooks/votes_01_gpreda-santander-eda-and-prediction/santander-eda-and-prediction.ipynb)
- [votes_02_jiweiliu-lgb-2-leaves-augment](notebooks/votes_02_jiweiliu-lgb-2-leaves-augment/lgb-2-leaves-augment.ipynb)
- [votes_03_yag320-list-of-fake-samples-and-public-private-lb-split](notebooks/votes_03_yag320-list-of-fake-samples-and-public-private-lb-split/list-of-fake-samples-and-public-private-lb-split.ipynb)
- [votes_04_cdeotte-200-magical-models-santander-0-920](notebooks/votes_04_cdeotte-200-magical-models-santander-0-920/200-magical-models-santander-0-920.ipynb)
- [votes_05_mjbahmani-santander-ml-explainability](notebooks/votes_05_mjbahmani-santander-ml-explainability/santander-ml-explainability.ipynb)
- [votes_06_cdeotte-modified-naive-bayes-santander-0-899](notebooks/votes_06_cdeotte-modified-naive-bayes-santander-0-899/modified-naive-bayes-santander-0-899.ipynb)
- [votes_07_jesucristo-santander-magic-lgb-0-901](notebooks/votes_07_jesucristo-santander-magic-lgb-0-901/santander-magic-lgb-0-901.ipynb)
- [votes_08_roydatascience-eda-pca-simple-lgbm-on-kfold-technique](notebooks/votes_08_roydatascience-eda-pca-simple-lgbm-on-kfold-technique/eda-pca-simple-lgbm-on-kfold-technique.ipynb)
- [votes_09_vinhnguyen-gpu-acceleration-for-lightgbm](notebooks/votes_09_vinhnguyen-gpu-acceleration-for-lightgbm/gpu-acceleration-for-lightgbm.ipynb)

The top-voted notebooks for this competition predominantly focus on establishing robust baselines using LightGBM and gradient boosting, complemented by extensive exploratory data analysis and memory optimization techniques. Contributors heavily emphasize lightweight data augmentation strategies (such as class-aware column shuffling) and novel feature engineering tricks (like value frequency counts and continuous embeddings) to handle severe class imbalance and anonymized tabular data. Several notebooks also explore interpretability, synthetic data detection, and hardware acceleration, demonstrating that simple, well-regularized pipelines often outperform complex architectures.
