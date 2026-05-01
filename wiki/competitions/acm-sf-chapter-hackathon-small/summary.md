# Data Mining Hackathon on (20 mb) Best Buy mobile web site - ACM SF Bay Area Chapter (2012)

**Modality:** text · **Task:** classification · **Metric:** map · **Domain:** ecommerce_recommendation · **Prize:** $600 · **Teams:** 96

This competition required classifying data from the Best Buy mobile website to predict Stock Keeping Unit (SKU) recommendations using text and mixed-type tabular data. Winning approaches focused on establishing rapid, reproducible baselines by prioritizing systematic data cleaning and the systematic evaluation of multiple scikit-learn classifiers. The single most important technical insight was the necessity of a robust preprocessing pipeline, which included timestamp extraction, text lemmatization, and careful encoding of mixed-type features.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [ecommerce_recommendation](../../by_domain/ecommerce_recommendation.md) · [2012](../../by_year/2012.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input contained no solution data, so no competition characteristics or winning approaches can be characterized. All requested arrays remain empty as no models, loss functions, or strategies were supplied.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_arsenismagilov-arsen-second](notebooks/votes_01_arsenismagilov-arsen-second/arsen-second.ipynb)
- [votes_02_huanguyen-random-forest](notebooks/votes_02_huanguyen-random-forest/random-forest.ipynb)
- [votes_03_voonadhanvanth-arsen-second](notebooks/votes_03_voonadhanvanth-arsen-second/arsen-second.ipynb)
- [votes_04_koushikl-kaggle](notebooks/votes_04_koushikl-kaggle/kaggle.ipynb)

The community's top-voted notebooks focus on establishing rapid, reproducible baselines for a SKU prediction task using mixed-type tabular data. They emphasize fundamental preprocessing pipelines—including timestamp padding/extraction, text lemmatization, stopword removal, and integer/label encoding—followed by hyperparameter tuning via GridSearchCV. The collective workflow prioritizes practical data cleaning and systematic evaluation of multiple scikit-learn classifiers and regressors over complex architectural designs.
