# ECML/PKDD 15: Taxi Trip Time Prediction (II) (2015)

**Modality:** tabular · **Task:** forecasting · **Metric:** rmsle · **Domain:** transportation · **Prize:** $250 · **Teams:** 345

The competition involved predicting taxi trip duration using tabular data derived from raw geospatial trajectories. While winning methodologies were not publicly documented, community efforts emphasized heuristic baselines and domain-driven feature engineering over complex machine learning models. The most critical technical insight was the efficient transformation of raw geospatial data into usable, interpretable features through techniques like rasterization, geodesic distance calculations, and spatial filtering.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [rmsle](../../by_metric/rmsle.md) · [transportation](../../by_domain/transportation.md) · [2015](../../by_year/2015.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_xx_14988](solutions/rank_xx_14988/solution.md)

The provided writeups are notably sparse, with the first-place entry serving primarily as a pointer to an external code repository and documentation rather than detailing technical methodology. The remaining submissions are brief announcements focused on achieving specific benchmark scores without disclosing implementation details. Consequently, the overall shape of winning approaches remains undisclosed in these texts, highlighting a trend of minimal public documentation for this competition.

## Notebooks Summary ([notebooks.json](notebooks.json))

The community's top-voted notebooks focus heavily on exploratory data analysis and heuristic baselines for a GPS trip duration prediction task, emphasizing spatial visualization, geodesic distance calculations, and inverse-distance weighting. Rather than deploying complex machine learning architectures, contributors prioritize interpretable, domain-driven feature engineering and memory-efficient data handling. These approaches demonstrate how raw geospatial trajectories can be efficiently rasterized, filtered, and mapped to travel time proxies without training models.
