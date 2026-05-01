# MLB Player Digital Engagement Forecasting (2021)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** sports_analytics · **Prize:** $50,000 · **Teams:** 852

This competition required forecasting MLB player digital engagement using complex, multi-modal sports data. Winning solutions utilized time-series aware pipelines and robust ensembling of diverse models like LightGBM, CatBoost, and Transformers. The most critical technical insight was maintaining strict temporal validation throughout the entire process to prevent data leakage.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2021](../../by_year/2021.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This competition focused on predicting MLB player digital engagement using historical game, box score, transactional, and social media data. Winning approaches predominantly leveraged time-series aware pipelines, carefully simulating inference time gaps to prevent leakage, and heavily relied on ensembling diverse architectures like LightGBM, CatBoost, GRUs, and Transformers. Success hinged on strict temporal validation, targeted feature engineering around pitcher/batter roles, and robust handling of seasonal and pandemic-related data anomalies.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ryanholbrook-getting-started-with-mlb-player-digital-engagement](notebooks/votes_01_ryanholbrook-getting-started-with-mlb-player-digital-engagement/getting-started-with-mlb-player-digital-engagement.ipynb)
- [votes_02_somayyehgholami-fork-of-lightgbm-catboost-ann-2505f2](notebooks/votes_02_somayyehgholami-fork-of-lightgbm-catboost-ann-2505f2/fork-of-lightgbm-catboost-ann-2505f2.ipynb)
- [votes_03_ulrich07-mlb-ann-with-lags-tf-keras](notebooks/votes_03_ulrich07-mlb-ann-with-lags-tf-keras/mlb-ann-with-lags-tf-keras.ipynb)
- [votes_04_lhagiimn-lightgbm-catboost-ann-2505f2](notebooks/votes_04_lhagiimn-lightgbm-catboost-ann-2505f2/lightgbm-catboost-ann-2505f2.ipynb)
- [votes_05_chumajin-eda-of-mlb-for-starter-version](notebooks/votes_05_chumajin-eda-of-mlb-for-starter-version/eda-of-mlb-for-starter-version.ipynb)
- [votes_06_columbia2131-mlb-lightgbm-starter-dataset-code-en-ja](notebooks/votes_06_columbia2131-mlb-lightgbm-starter-dataset-code-en-ja/mlb-lightgbm-starter-dataset-code-en-ja.ipynb)
- [votes_07_chumajin-eda-of-mlb-for-starter-english-ver](notebooks/votes_07_chumajin-eda-of-mlb-for-starter-english-ver/eda-of-mlb-for-starter-english-ver.ipynb)
- [votes_08_alokpattani-mlb-player-digital-engagement-data-exploration](notebooks/votes_08_alokpattani-mlb-player-digital-engagement-data-exploration/mlb-player-digital-engagement-data-exploration.ipynb)
- [votes_09_mlconsult-1-38-lb-lightgbm-with-target-statistics](notebooks/votes_09_mlconsult-1-38-lb-lightgbm-with-target-statistics/1-38-lb-lightgbm-with-target-statistics.ipynb)
- [votes_10_mrigendraagrawal-fork-of-1-35-lightgbm-ann-2505f2](notebooks/votes_10_mrigendraagrawal-fork-of-1-35-lightgbm-ann-2505f2/fork-of-1-35-lightgbm-ann-2505f2.ipynb)

The top-voted notebooks collectively establish a robust pipeline for the MLB Player Digital Engagement Forecasting competition, spanning comprehensive EDA of highly nested JSON sports data to practical baseline implementations. They emphasize temporal feature engineering—such as lag windows, Fourier components, and player-year descriptive statistics—alongside multi-target regression using LightGBM, CatBoost, and feedforward ANNs. A strong focus is placed on preventing data leakage through strict temporal validation, leveraging weighted blending across heterogeneous models, and navigating Kaggle's iterative submission environment.
