# How Much Did It Rain? (2015)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** weather_forecasting · **Prize:** $500 · **Teams:** 319

This competition involved forecasting rainfall using complex, messy radar sensor data. Winning approaches leveraged XGBoost on aggregated time-series features after rigorous data parsing and cleaning. The most critical technical insight was converting the predicted discrete probabilities into continuous distributions via CDFs to accurately optimize the Continuous Rank Probability Score.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [weather_forecasting](../../by_domain/weather_forecasting.md) · [2015](../../by_year/2015.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

Based on the provided input, specific technical details and methodologies are not available for synthesis. The winning approach's architecture, training strategy, and data processing pipeline remain undefined in this dataset. Further input containing populated solution analyses is required to characterize the competition dynamics and successful techniques.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_suchith0312-predicting-rainfall](notebooks/votes_01_suchith0312-predicting-rainfall/predicting-rainfall.ipynb)
- [votes_08_jihyeseo-rain-eda-need-to-unzip](notebooks/votes_08_jihyeseo-rain-eda-need-to-unzip/rain-eda-need-to-unzip.ipynb)

The top-voted notebooks collectively focus on exploratory data analysis (EDA) and baseline modeling for a meteorological rainfall prediction competition. They emphasize parsing messy, string-encoded radar sensor data, aggregating time-series features, and discretizing continuous targets into classification bins. Key technical contributions include leveraging XGBoost for tabular performance, converting discrete probabilities into continuous distributions via CDFs for CRPS evaluation, and identifying systematic sensor faults through distributional visualization.
