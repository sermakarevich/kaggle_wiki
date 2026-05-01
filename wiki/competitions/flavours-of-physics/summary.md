# Flavours of Physics: Finding τ  →  μμμ (2015)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** particle_physics · **Prize:** $15,000 · **Teams:** 673

This competition required analyzing LHCb data to calculate mother particle masses via classification. Winning solutions combined robust machine learning pipelines with careful physics-informed background event removal. The most critical technical insight was rigorously preventing data leakage and overfitting to auxiliary evaluation metrics like agreement and correlation checks.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [particle_physics](../../by_domain/particle_physics.md) · [2015](../../by_year/2015.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)

This particle physics competition focused on analyzing real and simulated LHCb data to calculate mother particle masses. Winning approaches ranged from highly concise, code-centric submissions to physics-informed pipelines that carefully handled background event removal. A recurring theme across the top solutions was the critical importance of preventing data leakage and limiting evaluation metric checks to avoid overfitting to agreement and correlation datasets.

## Notebooks Summary ([notebooks.json](notebooks.json))

The community's top-voted notebooks primarily focus on establishing robust baselines for binary classification tasks on tabular and physics-inspired datasets, emphasizing simple tree-based ensembles, deep pyramidal MLPs, and custom gradient boosting pipelines. Contributors frequently highlight practical data handling strategies, such as dropping problematic columns to pass validation checks, applying standard scaling or PCA, and engineering domain-specific features. Advanced approaches explore topological data analysis for exploratory insights and integrate specialized loss functions to optimize for distributional properties like flatness.
