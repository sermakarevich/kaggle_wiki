# Two Sigma: Using News to Predict Stock Movements (2018)

**Modality:** text · **Task:** forecasting · **Metric:** other · **Domain:** finance · **Prize:** $100,000 · **Teams:** 2,927

The competition required forecasting stock movements by analyzing textual news data. Successful approaches established robust baselines using gradient boosting (LightGBM) and neural networks (Keras), emphasizing comprehensive metadata aggregation and outlier handling. The most critical technical insight was implementing strict chronological data splitting to prevent look-ahead bias when modeling time-series financial predictions.

---

**Tags:** [text](../../by_modality/text.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2018](../../by_year/2018.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_dster-two-sigma-news-official-getting-started-kernel](notebooks/votes_01_dster-two-sigma-news-official-getting-started-kernel/two-sigma-news-official-getting-started-kernel.ipynb)
- [votes_02_artgor-eda-feature-engineering-and-everything](notebooks/votes_02_artgor-eda-feature-engineering-and-everything/eda-feature-engineering-and-everything.ipynb)
- [votes_03_qqgeogor-eda-script-67](notebooks/votes_03_qqgeogor-eda-script-67/eda-script-67.ipynb)
- [votes_04_bguberfain-a-simple-model-using-the-market-and-news-data](notebooks/votes_04_bguberfain-a-simple-model-using-the-market-and-news-data/a-simple-model-using-the-market-and-news-data.ipynb)
- [votes_05_christofhenkel-market-data-nn-baseline](notebooks/votes_05_christofhenkel-market-data-nn-baseline/market-data-nn-baseline.ipynb)
- [votes_06_ashishpatel26-bird-eye-view-of-two-sigma-nn-approach](notebooks/votes_06_ashishpatel26-bird-eye-view-of-two-sigma-nn-approach/bird-eye-view-of-two-sigma-nn-approach.ipynb)
- [votes_07_jsaguiar-baseline-with-news](notebooks/votes_07_jsaguiar-baseline-with-news/baseline-with-news.ipynb)
- [votes_08_kazuokiriyama-tuning-hyper-params-in-lgbm-achieve-0-66-in-lb](notebooks/votes_08_kazuokiriyama-tuning-hyper-params-in-lgbm-achieve-0-66-in-lb/tuning-hyper-params-in-lgbm-achieve-0-66-in-lb.ipynb)
- [votes_09_nareyko-prediction-based-on-test-data](notebooks/votes_09_nareyko-prediction-based-on-test-data/prediction-based-on-test-data.ipynb)
- [votes_10_dmdm02-complete-eda-voting-lightgbm](notebooks/votes_10_dmdm02-complete-eda-voting-lightgbm/complete-eda-voting-lightgbm.ipynb)

The community's top-voted notebooks primarily establish robust financial baselines using LightGBM and Keras neural networks, emphasizing strict chronological data splitting to prevent look-ahead bias. They extensively cover exploratory data analysis, outlier correction, and metadata aggregation from news sources, while demonstrating practical techniques for handling Kaggle's custom environment constraints and competition-specific evaluation metrics.
