# M5 Forecasting - Accuracy (2020)

**Modality:** time_series · **Task:** forecasting · **Metric:** other · **Domain:** retail_forecasting · **Prize:** $50,000 · **Teams:** 5,558

The M5 Forecasting competition required predicting hierarchical retail sales across multiple time horizons, demanding robust handling of intermittent demand and complex temporal dependencies. Winning solutions predominantly utilized gradient boosting frameworks like LightGBM with specialized loss functions, or advanced deep learning models such as DeepAR. The most critical technical insight is the necessity of strict temporal validation and careful feature engineering to manage the high variance inherent in hierarchical time series data.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [retail_forecasting](../../by_domain/retail_forecasting.md) · [2020](../../by_year/2020.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_219](solutions/rank_219/solution.md)
- [rank_xx_133551](solutions/rank_xx_133551/solution.md)

The M5 forecasting competition challenged participants to predict hierarchical retail sales across multiple time horizons, emphasizing robust validation strategies and careful handling of intermittent demand and zero-gap artifacts. Winning approaches predominantly leveraged gradient boosting frameworks like LightGBM, often combined with custom loss functions such as Tweedie, while strategically navigating the high variance of cross-validation metrics. Successful strategies ranged from straightforward hierarchical feature engineering and recursive lag ensembling to advanced deep learning adaptations like modified DeepAR and end-to-end N-BEATS architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_robikscube-m5-forecasting-starter-data-exploration](notebooks/votes_02_robikscube-m5-forecasting-starter-data-exploration/m5-forecasting-starter-data-exploration.ipynb)
- [votes_03_kneroma-m5-first-public-notebook-under-0-50](notebooks/votes_03_kneroma-m5-first-public-notebook-under-0-50/m5-first-public-notebook-under-0-50.ipynb)
- [votes_04_anshuls235-time-series-forecasting-eda-fe-modelling](notebooks/votes_04_anshuls235-time-series-forecasting-eda-fe-modelling/time-series-forecasting-eda-fe-modelling.ipynb)
- [votes_05_kyakovlev-m5-three-shades-of-dark-darker-magic](notebooks/votes_05_kyakovlev-m5-three-shades-of-dark-darker-magic/m5-three-shades-of-dark-darker-magic.ipynb)
- [votes_06_tarunpaparaju-m5-competition-eda-models](notebooks/votes_06_tarunpaparaju-m5-competition-eda-models/m5-competition-eda-models.ipynb)
- [votes_07_ragnar123-very-fst-model](notebooks/votes_07_ragnar123-very-fst-model/very-fst-model.ipynb)
- [votes_08_kyakovlev-m5-simple-fe](notebooks/votes_08_kyakovlev-m5-simple-fe/m5-simple-fe.ipynb)
- [votes_09_omershect-learning-pytorch-lstm-deep-learning-with-m5-data](notebooks/votes_09_omershect-learning-pytorch-lstm-deep-learning-with-m5-data/learning-pytorch-lstm-deep-learning-with-m5-data.ipynb)
- [votes_10_harupy-m5-baseline](notebooks/votes_10_harupy-m5-baseline/m5-baseline.ipynb)

The top-voted notebooks for the M5 Forecasting competition primarily focus on exploratory data analysis, memory-efficient baselines, and extensive feature engineering for hierarchical time series data. The community heavily favors gradient boosting models like LightGBM, supplemented by classical statistical methods and deep learning architectures like LSTMs. Key techniques revolve around wide-to-long data reshaping, aggressive dtype downcasting, lag/rolling window construction, and strict temporal validation to prevent leakage.
