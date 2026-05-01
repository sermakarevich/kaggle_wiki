# ECML/PKDD 15: Taxi Trajectory Prediction (I) (2015)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** mobility · **Prize:** $250 · **Teams:** 381

This competition required forecasting future taxi trajectories using tabular data, evaluated by averaged Haversine Distance. Top solutions emphasized robust baseline models and strategic feature engineering over complex deep learning, proving that simplicity and domain-specific insights were paramount. The most critical technical insight involved memory-efficient parsing of JSON polylines and rigorous spatial outlier filtering to stabilize feature inputs.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [mobility](../../by_domain/mobility.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

This competition featured a diverse range of top submissions, spanning from traditional machine learning pipelines to non-ML heuristic methods. Winning approaches generally prioritized robust baseline modeling, careful validation, and domain-specific insights over complex deep learning architectures. The provided writeups highlight that simplicity and strategic feature utilization were key differentiators among the highest-ranked solutions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_hunter0007-trajectory-prediction-ensemble-aws-solution](notebooks/votes_02_hunter0007-trajectory-prediction-ensemble-aws-solution/trajectory-prediction-ensemble-aws-solution.ipynb)
- [votes_03_dahouda-taxi-trajectory-prediction-i](notebooks/votes_03_dahouda-taxi-trajectory-prediction-i/taxi-trajectory-prediction-i.ipynb)
- [votes_04_urayukitaka-prediction-taxi-trajectory](notebooks/votes_04_urayukitaka-prediction-taxi-trajectory/prediction-taxi-trajectory.ipynb)
- [votes_10_anjilasubedi-taxi-trajectory-eda-and-prediction](notebooks/votes_10_anjilasubedi-taxi-trajectory-eda-and-prediction/taxi-trajectory-eda-and-prediction.ipynb)

The top-voted notebooks split between exploratory spatial analysis and tabular baseline modeling for taxi trajectory prediction. EDA efforts concentrate on memory-efficient chunked parsing of JSON polylines, 2D spatial density heatmaps with log scaling, and KMeans clustering of trip endpoints. Baseline pipelines standardize on extracting start/end coordinates and temporal deltas from raw strings, applying strict spatial outlier filters, and benchmarking scikit-learn regressors for multi-output destination prediction.
