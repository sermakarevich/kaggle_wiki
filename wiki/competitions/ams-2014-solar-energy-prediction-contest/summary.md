# AMS 2013-2014 Solar Energy Prediction Contest (2013)

**Modality:** tabular · **Task:** forecasting · **Metric:** mae · **Domain:** energy_forecasting · **Prize:** $1,000 · **Teams:** 160

This competition focused on forecasting solar energy output using complex, multi-format meteorological data. Winning approaches established robust baselines by combining diverse machine learning models with rigorous data engineering pipelines. The most critical technical insight involved bridging gridded netCDF data with point-based station targets, necessitating techniques like Haversine mapping and PCA dimensionality reduction.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [mae](../../by_metric/mae.md) · [energy_forecasting](../../by_domain/energy_forecasting.md) · [2013](../../by_year/2013.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_6321](solutions/rank_xx_6321/solution.md)

The provided input contained no data or insights across the two solutions. Consequently, no specific competition characteristics or winning approaches can be characterized at this time.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_semanurkps-ams-traditional-incremental-solar-power-prediction](notebooks/votes_01_semanurkps-ams-traditional-incremental-solar-power-prediction/ams-traditional-incremental-solar-power-prediction.ipynb)
- [votes_02_mohitkhurana21-mk-wind-forecast](notebooks/votes_02_mohitkhurana21-mk-wind-forecast/mk-wind-forecast.ipynb)
- [votes_03_amansolanke-minor-project](notebooks/votes_03_amansolanke-minor-project/minor-project.ipynb)
- [votes_04_kriishukla-project](notebooks/votes_04_kriishukla-project/project.ipynb)
- [votes_05_davidefiocco-solar-prediction-contest-with-xarray](notebooks/votes_05_davidefiocco-solar-prediction-contest-with-xarray/solar-prediction-contest-with-xarray.ipynb)

The community's top notebooks primarily establish robust baselines for solar and wind energy prediction, focusing on bridging gridded netCDF meteorological data with point-based station targets. They emphasize practical data engineering techniques like PCA dimensionality reduction, Haversine geospatial mapping, and temporal aggregation, while benchmarking a wide range of traditional regressors, online learning models, and tree-based architectures. Readers are guided through complete pipelines that handle multi-format scientific data, apply consistent preprocessing, and validate performance using holdout splits or grid search.
