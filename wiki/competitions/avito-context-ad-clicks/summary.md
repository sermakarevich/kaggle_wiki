# Avito Context Ad Clicks (2015)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** advertising · **Prize:** $20,000 · **Teams:** 413

This competition involved classifying ad clicks using contextual and user data, measured by Log Loss. Successful approaches focused on establishing rapid baselines using models like FTRL-Proximal and Logistic Regression. The most critical technical insight was implementing memory-efficient data ingestion and hash-based feature representation to handle the sparse, imbalanced nature of the ad click data.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [advertising](../../by_domain/advertising.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)

The provided writeup for the 2nd place solution serves primarily as a brief acknowledgment, directing readers to an external repository for implementation details rather than outlining technical methodology. Consequently, the available documentation lacks explicit descriptions of model architectures, training strategies, or data processing pipelines typically found in top Kaggle solutions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_05_rahulpatel11315-read-data-from-tsv-file-using-pandas-dataframe](notebooks/votes_05_rahulpatel11315-read-data-from-tsv-file-using-pandas-dataframe/read-data-from-tsv-file-using-pandas-dataframe.ipynb)

The top-voted notebooks primarily focus on establishing rapid baselines using simple models like FTRL-Proximal and Logistic Regression, alongside practical utilities for loading and parsing TSV/CSV files and SQLite databases. They emphasize memory-efficient data ingestion, hash-based feature representation, and initial exploratory analysis to verify dataset structures and class distributions. These contributions collectively highlight foundational workflows for handling sparse, imbalanced ad click prediction data without heavy framework dependencies.
