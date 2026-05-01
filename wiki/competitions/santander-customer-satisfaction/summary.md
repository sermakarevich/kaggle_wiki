# Santander Customer Satisfaction (2016)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** banking · **Prize:** $60,000 · **Teams:** 5,115

The competition involved classifying customer satisfaction using highly imbalanced and noisy tabular banking data. Winning approaches required robust data cleaning, explicit noise removal, and sophisticated multi-model ensembling to achieve generalization. The most critical technical insight is the necessity of balancing undersampling and rigorous validation to mitigate the effects of severe class imbalance and label noise.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [banking](../../by_domain/banking.md) · [2016](../../by_year/2016.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_44](solutions/rank_44/solution.md)

The competition centers on highly imbalanced datasets with significant label noise, demanding robust data cleaning and partitioning strategies alongside diverse modeling techniques. Winning approaches span from collaborative, strategy-driven pipelines to technical solutions that explicitly target noise removal, balanced undersampling, and multi-model ensembling to ensure generalization.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_prashant111-comprehensive-guide-on-feature-selection](notebooks/votes_01_prashant111-comprehensive-guide-on-feature-selection/comprehensive-guide-on-feature-selection.ipynb)
- [votes_02_cast42-exploring-features](notebooks/votes_02_cast42-exploring-features/exploring-features.ipynb)
- [votes_04_selfishgene-advanced-feature-exploration](notebooks/votes_04_selfishgene-advanced-feature-exploration/advanced-feature-exploration.ipynb)
- [votes_07_carlmcbrideellis-tabnet-simple-binary-classification-example](notebooks/votes_07_carlmcbrideellis-tabnet-simple-binary-classification-example/tabnet-simple-binary-classification-example.ipynb)
- [votes_08_jlramirez-ciencias-de-datos-tarea-2](notebooks/votes_08_jlramirez-ciencias-de-datos-tarea-2/ciencias-de-datos-tarea-2.ipynb)
- [votes_09_selfishgene-basic-feature-exploration](notebooks/votes_09_selfishgene-basic-feature-exploration/basic-feature-exploration.ipynb)
- [votes_10_solegalli-feature-selection-with-feature-engine](notebooks/votes_10_solegalli-feature-selection-with-feature-engine/feature-selection-with-feature-engine.ipynb)

The top-voted notebooks collectively emphasize a structured workflow starting with rigorous exploratory data analysis and sentinel value handling, followed by systematic feature selection and engineering techniques like PCA, correlation-based reduction, and automated pipelines. Baseline modeling heavily favors tree-based ensembles (XGBoost, GradientBoosting) and lightweight deep learning (TabNet), often incorporating early stopping, class imbalance adjustments, and holdout validation. The community highlights practical tricks such as log-transformations for skewed distributions, redundancy-aware combination clustering, and leveraging specialized libraries like feature-engine and mlxtend to streamline preprocessing.
