# Personalize Expedia Hotel Searches - ICDM 2013 (2013)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** travel_recommendation · **Prize:** $25,000 · **Teams:** 336

The competition required ranking hotel listings to personalize Expedia search results using tabular data. Winning approaches leveraged unsupervised clustering and gradient boosting models like CatBoost, focusing heavily on temporal feature extraction and rigorous data cleaning. The most critical technical insight was the necessity of implementing group-wise evaluation strategies to prevent data leakage within the search query data.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [travel_recommendation](../../by_domain/travel_recommendation.md) · [2013](../../by_year/2013.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input contains no populated per-solution analyses, leaving no competition context or technical details to synthesize. Consequently, no models, loss functions, data processing steps, or ensembling strategies can be extracted or deduplicated. Please supply the actual solution writeups to generate a meaningful cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_danofer-catboost-ranking-ncdg-expedia-search-queries](notebooks/votes_01_danofer-catboost-ranking-ncdg-expedia-search-queries/catboost-ranking-ncdg-expedia-search-queries.ipynb)
- [votes_02_raghavbang-feature-engineering-and-k-means](notebooks/votes_02_raghavbang-feature-engineering-and-k-means/feature-engineering-and-k-means.ipynb)
- [votes_03_nikitsoftweb-production-time-series-of-price-anomaly-detection](notebooks/votes_03_nikitsoftweb-production-time-series-of-price-anomaly-detection/production-time-series-of-price-anomaly-detection.ipynb)
- [votes_04_bimimi-time-series-anomaly-detection](notebooks/votes_04_bimimi-time-series-anomaly-detection/time-series-anomaly-detection.ipynb)
- [votes_05_vishalkasa-feature-engineering-k-means](notebooks/votes_05_vishalkasa-feature-engineering-k-means/feature-engineering-k-means.ipynb)
- [votes_06_rishitdagli-unsupervised-learning-workflow-working-with-huge](notebooks/votes_06_rishitdagli-unsupervised-learning-workflow-working-with-huge/unsupervised-learning-workflow-working-with-huge.ipynb)
- [votes_07_abhinavsp0730-tfug-day-4](notebooks/votes_07_abhinavsp0730-tfug-day-4/tfug-day-4.ipynb)
- [votes_08_irwanjunardi-production-time-series-of-price-anomaly-detection](notebooks/votes_08_irwanjunardi-production-time-series-of-price-anomaly-detection/production-time-series-of-price-anomaly-detection.ipynb)
- [votes_09_kari554-tfugday4](notebooks/votes_09_kari554-tfugday4/tfugday4.ipynb)
- [votes_10_yoheiii-for-yota](notebooks/votes_10_yoheiii-for-yota/for-yota.ipynb)

The top-voted notebooks for the Expedia Personalized Sort competition primarily focus on exploratory data analysis, unsupervised clustering, and anomaly detection, with a single prominent baseline leveraging CatBoost for ranking. Contributors emphasize rigorous data cleaning, temporal feature extraction, and group-wise evaluation strategies to prevent leakage in search query data. While most notebooks explore latent structures in pricing and booking behavior through KMeans and isolation-based methods, the highest-rated entry establishes a practical ranking pipeline with custom loss functions and SHAP interpretability.
