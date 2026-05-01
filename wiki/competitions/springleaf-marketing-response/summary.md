# Springleaf Marketing Response (2015)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** marketing · **Prize:** $100,000 · **Teams:** 2,221

This competition was a tabular classification task focused on predicting marketing responses, optimized using the Area Under the ROC Curve. Winning solutions utilized lightweight tree-based models and automated ensembling, prioritizing memory efficiency and simple feature transformations over deep learning complexity. The most critical insight is that strong performance in this domain often stems from optimizing the AUC metric directly using robust, low-overhead pipelines rather than relying on extensive preprocessing or complex architectures.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [marketing](../../by_domain/marketing.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_30](solutions/rank_30/solution.md)
- [rank_xx_15948](solutions/rank_xx_15948/solution.md)
- [rank_xx_15965](solutions/rank_xx_15965/solution.md)
- [rank_xx_15973](solutions/rank_xx_15973/solution.md)
- [rank_xx_16940](solutions/rank_xx_16940/solution.md)

This competition appears to be a tabular classification task where baseline performance is heavily influenced by simple feature transformations and probabilistic outputs rather than complex architectures. Winning approaches predominantly leverage lightweight tree-based models and automated sklearn ensembling, emphasizing memory optimization, minimal preprocessing, and direct AUC optimization over hard class predictions.

## Notebooks Summary ([notebooks.json](notebooks.json))

The top-voted notebooks primarily focus on building efficient, low-memory baselines for click-through rate prediction using custom implementations of FTRL-Proximal and SGD logistic regression, alongside XGBoost with learning rate decay. Rather than extensive exploratory data analysis, they emphasize practical feature tricks like hash trick encoding and adaptive learning rates to handle high-dimensional sparse data. These approaches demonstrate how lightweight, from-scratch pipelines can serve as strong foundational models for tabular CTR competitions.
