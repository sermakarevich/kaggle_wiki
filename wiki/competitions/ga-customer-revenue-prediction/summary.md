# Google Analytics Customer Revenue Prediction (2018)

**Modality:** tabular · **Task:** regression · **Metric:** rmse · **Domain:** ecommerce_analytics · **Prize:** $45,000 · **Teams:** 3,611

The competition involved predicting customer revenue and transaction volumes using historical web analytics data. Winning approaches employed a two-stage pipeline, decomposing the problem into classification and regression tasks, which significantly outperformed direct regression baselines. The most critical technical insight was implementing strict temporal windowing and time-aware cross-validation to prevent data leakage from the session data.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [ecommerce_analytics](../../by_domain/ecommerce_analytics.md) · [2018](../../by_year/2018.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)

The competition focused on predicting customer returns and transaction volumes using historical session data. Winning approaches relied on a two-stage pipeline that decomposed the problem into classification and regression tasks, coupled with strict temporal windowing to prevent data leakage. This strategic decomposition and careful handling of historical gaps proved significantly more effective than direct regression baselines.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sudalairajkumar-simple-exploration-baseline-ga-customer-revenue](notebooks/votes_01_sudalairajkumar-simple-exploration-baseline-ga-customer-revenue/simple-exploration-baseline-ga-customer-revenue.ipynb)
- [votes_02_julian3833-1-quick-start-read-csv-and-flatten-json-fields](notebooks/votes_02_julian3833-1-quick-start-read-csv-and-flatten-json-fields/1-quick-start-read-csv-and-flatten-json-fields.ipynb)
- [votes_04_kabure-exploring-the-consumer-patterns-ml-pipeline](notebooks/votes_04_kabure-exploring-the-consumer-patterns-ml-pipeline/exploring-the-consumer-patterns-ml-pipeline.ipynb)
- [votes_06_ogrellier-teach-lightgbm-to-sum-predictions](notebooks/votes_06_ogrellier-teach-lightgbm-to-sum-predictions/teach-lightgbm-to-sum-predictions.ipynb)
- [votes_07_ogrellier-i-have-seen-the-future](notebooks/votes_07_ogrellier-i-have-seen-the-future/i-have-seen-the-future.ipynb)
- [votes_08_pavansanagapati-google-analytics-simple-exploration](notebooks/votes_08_pavansanagapati-google-analytics-simple-exploration/google-analytics-simple-exploration.ipynb)

The community's top-voted notebooks for this competition primarily focus on establishing robust statistical and LightGBM baselines, conducting extensive exploratory data analysis on nested session-level web analytics data, and demonstrating hierarchical two-stage modeling pipelines. They consistently emphasize handling extreme target skew through log transformations, implementing time-aware or GroupKFold cross-validation strategies to prevent leakage, and engineering user-level aggregations from raw session metrics.
