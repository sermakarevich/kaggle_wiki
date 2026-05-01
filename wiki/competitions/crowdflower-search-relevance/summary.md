# Crowdflower Search Results Relevance (2015)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** search_relevance · **Prize:** $20,000 · **Teams:** 1,324

This competition required classifying search result relevance using tabular and text data, with top solutions relying heavily on gradient boosting models and rigorous feature selection. Successful approaches established strong text baselines using TF-IDF vectorization and lightweight stacking ensembles. The most critical technical insight is the necessity of metric-aligned hyperparameter tuning to optimize performance specifically against the Quadratic Weighted Kappa evaluation metric.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [search_relevance](../../by_domain/search_relevance.md) · [2015](../../by_year/2015.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_07](solutions/rank_07/solution.md)

The provided writeups cover top solutions for the CrowdFlower and Quartet Kaggle competitions, with most posts serving as preliminary announcements that direct readers to external repositories for full technical details. The available technical insights highlight a reliance on gradient boosting models and rigorous feature selection techniques to drive performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

The community's top-voted notebooks primarily focus on establishing strong text-based baselines using scikit-learn pipelines, with a heavy emphasis on TF-IDF vectorization, dimensionality reduction, and simple classifiers like SVMs and Random Forests. Several contributions extend beyond standard modeling by introducing custom semantic distance metrics, interactive visualization utilities, and in-depth explorations of the quadratic weighted kappa evaluation metric. Collectively, they highlight practical workflows for metric-aligned hyperparameter tuning, robust text preprocessing, and lightweight stacking ensembles to quickly improve baseline performance.
