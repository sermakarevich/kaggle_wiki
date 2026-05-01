# New York City Taxi Trip Duration (2017)

**Modality:** tabular · **Task:** regression · **Metric:** rmsle · **Domain:** transportation · **Prize:** $30,000 · **Teams:** 1,254

This competition required predicting NYC taxi trip duration using tabular data, demanding sophisticated feature engineering across spatial, temporal, and route dimensions. Top solutions utilized multi-layer stacking ensembles combining tree-based and linear models, heavily relying on coordinate transformations and external routing data for feature generation. The most critical technical insight involves transforming raw coordinates and route dictionaries to align with underlying urban grid structures, significantly improving predictive power.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmsle](../../by_metric/rmsle.md) · [transportation](../../by_domain/transportation.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_04](solutions/rank_04/solution.md)

This competition centered on trip prediction, where top solutions prioritized comprehensive spatial, temporal, and route-based feature engineering. Winning approaches consistently leveraged coordinate transformations to align with urban grid layouts, dimensionality reduction on route dictionaries, and multi-layer stacking ensembles to combine tree-based and linear models.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_maheshdadhich-strength-of-visualization-python-visuals-tutorial](notebooks/votes_02_maheshdadhich-strength-of-visualization-python-visuals-tutorial/strength-of-visualization-python-visuals-tutorial.ipynb)
- [votes_03_gaborfodor-from-eda-to-the-top-lb-0-367](notebooks/votes_03_gaborfodor-from-eda-to-the-top-lb-0-367/from-eda-to-the-top-lb-0-367.ipynb)
- [votes_04_drgilermo-dynamics-of-new-york-city-animation](notebooks/votes_04_drgilermo-dynamics-of-new-york-city-animation/dynamics-of-new-york-city-animation.ipynb)
- [votes_05_karelrv-nyct-from-a-to-z-with-xgboost-tutorial](notebooks/votes_05_karelrv-nyct-from-a-to-z-with-xgboost-tutorial/nyct-from-a-to-z-with-xgboost-tutorial.ipynb)
- [votes_06_selfishgene-yellow-cabs-tell-the-story-of-new-york-city](notebooks/votes_06_selfishgene-yellow-cabs-tell-the-story-of-new-york-city/yellow-cabs-tell-the-story-of-new-york-city.ipynb)
- [votes_07_crailtap-basic-network-analysis-tutorial](notebooks/votes_07_crailtap-basic-network-analysis-tutorial/basic-network-analysis-tutorial.ipynb)
- [votes_08_poonaml-last-cab-to-new-york-animated-heatmap-trips-folium](notebooks/votes_08_poonaml-last-cab-to-new-york-animated-heatmap-trips-folium/last-cab-to-new-york-animated-heatmap-trips-folium.ipynb)
- [votes_10_quentinmonmousseau-ml-workflow-lightgbm-0-37-randomforest-0-39](notebooks/votes_10_quentinmonmousseau-ml-workflow-lightgbm-0-37-randomforest-0-39/ml-workflow-lightgbm-0-37-randomforest-0-39.ipynb)

The community's top-voted notebooks primarily focus on comprehensive geospatial and temporal EDA, extensive feature engineering leveraging external OSRM routing data and coordinate clustering, and baseline modeling using gradient boosting and tree-based architectures. They consistently emphasize handling right-skewed targets via log-transformation, filtering spatial/temporal outliers, and utilizing diverse visualization libraries to uncover urban mobility patterns. The collective workflow demonstrates a strong preference for XGBoost and LightGBM as primary regressors, supported by rigorous validation strategies and careful data cleaning pipelines.
