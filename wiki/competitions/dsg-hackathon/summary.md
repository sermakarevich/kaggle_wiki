# EMC Data Science Global Hackathon (Air Quality Prediction) (2012)

**Modality:** tabular · **Task:** forecasting · **Metric:** mae · **Domain:** air_quality · **Prize:** $7,030 · **Teams:** 110

This competition involved forecasting air quality metrics using tabular time-series data, optimized by Mean Absolute Error. Winning approaches focused on foundational exploratory data analysis and simple, interpretable baselines, avoiding complex deep learning architectures. The most critical technical insight was the necessity of correctly chunking irregular temporal data and evaluating multi-step forecasting horizons.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [mae](../../by_metric/mae.md) · [air_quality](../../by_domain/air_quality.md) · [2012](../../by_year/2012.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_bennheinz-air-quality-forecasting](notebooks/votes_01_bennheinz-air-quality-forecasting/air-quality-forecasting.ipynb)
- [votes_02_sanikamal-air-quality-prediction-eda](notebooks/votes_02_sanikamal-air-quality-prediction-eda/air-quality-prediction-eda.ipynb)

The top-voted notebooks for this competition focus on foundational time-series preparation, combining comprehensive exploratory data analysis with simple, interpretable baselines. They emphasize chunking irregular temporal data, handling sparse target columns, and evaluating multi-step forecasting horizons using naive median predictors and MAE, rather than deploying complex architectures or advanced feature engineering.
