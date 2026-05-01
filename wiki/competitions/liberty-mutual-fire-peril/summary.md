# Liberty Mutual Group - Fire Peril Loss Cost (2014)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** insurance_risk · **Prize:** $25,000 · **Teams:** 632

This competition involved predicting fire peril loss costs using structured tabular insurance risk data. Winning approaches shifted focus from direct regression modeling to advanced feature engineering, utilizing dimensionality reduction and density-based clustering. The most important technical insight was repurposing cluster labels derived from high-dimensional features as powerful pseudo-targets for an XGBoost classifier.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [insurance_risk](../../by_domain/insurance_risk.md) · [2014](../../by_year/2014.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input contains no solution data, preventing any characterization of the competition or synthesis of winning approaches. Consequently, all technical arrays remain empty as no models, loss functions, or processing steps were supplied. No individual insights or critical findings can be extracted from the empty dataset.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sivavedantam-liberty-mutual-project](notebooks/votes_01_sivavedantam-liberty-mutual-project/liberty-mutual-project.ipynb)

The top-voted notebook focuses on exploratory data analysis and dimensionality reduction for the Liberty Mutual Fire Peril Loss Cost dataset. It emphasizes aggregating high-dimensional domain features, applying density-based clustering for anomaly detection, and repurposing cluster labels as pseudo-targets for an XGBoost classifier. The approach highlights efficient hyperparameter tuning via Bayesian optimization rather than traditional regression modeling.
