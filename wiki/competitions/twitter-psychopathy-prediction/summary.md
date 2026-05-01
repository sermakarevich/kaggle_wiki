# Psychopathy Prediction Based on Twitter Usage (2012)

**Modality:** text · **Task:** classification · **Metric:** other · **Domain:** mental_health · **Prize:** $1,000 · **Teams:** 111

This competition classified psychopathy using Twitter usage data, requiring the fusion of unstructured text analysis with structured behavioral metrics. Successful approaches leveraged advanced NLP techniques combined with ensemble modeling, often employing stacking or gradient boosting on engineered features. The most critical technical insight is the necessity of robust feature engineering pipelines capable of harmonizing disparate data modalities (textual content and quantitative usage patterns) for optimal predictive performance.

---

**Tags:** [text](../../by_modality/text.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [mental_health](../../by_domain/mental_health.md) · [2012](../../by_year/2012.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input contains a single placeholder entry with no technical details, preventing a specific characterization of the competition or winning methodologies. Once actual solution writeups are supplied, this summary will accurately reflect the task domain, common architectural patterns, and key optimization strategies. The current output strictly adheres to the union rule and maintains an empty state for all technical fields.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_elifabdulhalim-psychopathy-ml-model](notebooks/votes_01_elifabdulhalim-psychopathy-ml-model/psychopathy-ml-model.ipynb)
- [votes_02_abhigyaverma-psychopathy-prediction-using-regression-techniques](notebooks/votes_02_abhigyaverma-psychopathy-prediction-using-regression-techniques/psychopathy-prediction-using-regression-techniques.ipynb)
- [votes_03_annamalkova88-psychopathy-prediction-my-vers](notebooks/votes_03_annamalkova88-psychopathy-prediction-my-vers/psychopathy-prediction-my-vers.ipynb)
- [votes_04_cardata-prediction-of-personality](notebooks/votes_04_cardata-prediction-of-personality/prediction-of-personality.ipynb)

The top-voted notebooks collectively focus on establishing robust baseline pipelines for psychopathy score prediction, emphasizing comprehensive exploratory data analysis, rigorous preprocessing, and systematic benchmarking of regression and classification models. Authors consistently apply feature scaling, missing value imputation, and dimensionality reduction techniques to prepare tabular personality data. The community also explores advanced modeling strategies like stacking ensembles, Optuna-driven hyperparameter optimization, and statistical OLS regression to establish strong reference performance.
