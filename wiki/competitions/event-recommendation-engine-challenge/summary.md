# Event Recommendation Engine Challenge (2013)

**Modality:** tabular · **Task:** classification · **Metric:** map · **Domain:** event_recommendation · **Prize:** $5,000 · **Teams:** 223

This competition involved classifying event recommendations using multi-table tabular data. Successful approaches established strong baselines using embedding-based collaborative filtering, emphasizing robust data preparation and interpretable models. The single most important technical insight was the necessity of comprehensive preprocessing, specifically handling nested string lists and incorporating temporal feature engineering.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [event_recommendation](../../by_domain/event_recommendation.md) · [2013](../../by_year/2013.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_tombalu-event-recommendation-mldm-eda](notebooks/votes_01_tombalu-event-recommendation-mldm-eda/event-recommendation-mldm-eda.ipynb)
- [votes_02_imenbenamar1-recommandationsystem](notebooks/votes_02_imenbenamar1-recommandationsystem/recommandationsystem.ipynb)
- [votes_03_dmitrysolod-notebookf8c11970ec](notebooks/votes_03_dmitrysolod-notebookf8c11970ec/notebookf8c11970ec.ipynb)
- [votes_04_dmitrysolod-notebookda31d395bb](notebooks/votes_04_dmitrysolod-notebookda31d395bb/notebookda31d395bb.ipynb)
- [votes_05_ashleshbshetty-eventrecommandationsystem](notebooks/votes_05_ashleshbshetty-eventrecommandationsystem/eventrecommandationsystem.ipynb)
- [votes_06_dmitrysolod-notebook7a1935e479](notebooks/votes_06_dmitrysolod-notebook7a1935e479/notebook7a1935e479.ipynb)

The community's top notebooks focus on comprehensive EDA of multi-table event recommendation data, establish fast tabular and deep learning baselines, and demonstrate essential preprocessing techniques like parsing nested string lists and handling class imbalance. While most approaches rely on straightforward holdout validation and embedding-based collaborative filtering, a few notebooks highlight the importance of temporal feature engineering and efficient large-scale data loading with Dask. The collective effort prioritizes robust data preparation and interpretable baselines over complex ensembling or advanced architectures.
