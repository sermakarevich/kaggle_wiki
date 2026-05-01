# Expedia Hotel Recommendations (2016)

**Modality:** tabular · **Task:** classification · **Metric:** map · **Domain:** hotels_and_accommodations · **Prize:** $25,000 · **Teams:** 1,971

This competition required predicting the top hotel clusters for users using historical booking and location data. Winning solutions focused on structuring the problem as a pairwise ranking task, utilizing factorization machines and XGBoost on temporally validated, cluster-specific data. The most critical technical insight was the necessity of strict temporal validation and spatial feature engineering to prevent data leakage and accurately model geographic relationships.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [map](../../by_metric/map.md) · [hotels_and_accommodations](../../by_domain/hotels_and_accommodations.md) · [2016](../../by_year/2016.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)

This hotel recommendation competition focused on predicting top hotel clusters for users based on historical booking and location data. Winning approaches heavily emphasized strict temporal validation to prevent data leakage, sphere-mapped distance features to capture spatial relationships, and factorization machines to model high-cardinality categorical interactions. The top solution ultimately structured the task as a pairwise ranking problem using XGBoost on bursted, cluster-specific rows to maximize predictive lift.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_dvasyukova-predict-hotel-type-with-pandas](notebooks/votes_01_dvasyukova-predict-hotel-type-with-pandas/predict-hotel-type-with-pandas.ipynb)
- [votes_03_ajay1216-practical-guide-on-data-preprocessing-in-python](notebooks/votes_03_ajay1216-practical-guide-on-data-preprocessing-in-python/practical-guide-on-data-preprocessing-in-python.ipynb)
- [votes_04_wendykan-map-k-demo](notebooks/votes_04_wendykan-map-k-demo/map-k-demo.ipynb)
- [votes_05_domesc-explore-data](notebooks/votes_05_domesc-explore-data/explore-data.ipynb)
- [votes_07_omarelgabry-explore-expedia-search-data](notebooks/votes_07_omarelgabry-explore-expedia-search-data/explore-expedia-search-data.ipynb)
- [votes_08_jiaofenx-expedia-hotel-recommendations](notebooks/votes_08_jiaofenx-expedia-hotel-recommendations/expedia-hotel-recommendations.ipynb)
- [votes_10_dvasyukova-the-locations-puzzle](notebooks/votes_10_dvasyukova-the-locations-puzzle/the-locations-puzzle.ipynb)

The top-voted notebooks primarily focus on establishing fast, interpretable baselines for hotel recommendation tasks using frequency-based aggregation and weighted booking metrics, alongside practical tutorials on data preprocessing and evaluation metrics. Contributors emphasize memory-efficient data ingestion, strategic feature engineering from timestamps and geographic distances, and robust fallback strategies for unseen contexts. While no complex architectures or loss functions are explored, the community heavily leverages pandas, numpy, and visualization libraries to derive strong heuristic solutions and decode anonymized location data.
