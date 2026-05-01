# M5 Forecasting - Uncertainty (2020)

**Modality:** time_series · **Task:** forecasting · **Metric:** other · **Domain:** retail_forecasting · **Prize:** $50,000 · **Teams:** 907

The M5 Forecasting competition required predicting granular, hierarchical retail sales while accurately estimating the associated uncertainty. Winning solutions combined scalable machine learning models, such as LightGBM and DeepAR, with tailored statistical state-space methods. The most critical technical insight was the necessity of robust hierarchical aggregation and implementing quantile regression strategies to model the full predictive distribution rather than just a point estimate.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [retail_forecasting](../../by_domain/retail_forecasting.md) · [2020](../../by_year/2020.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_11](solutions/rank_11/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_24](solutions/rank_24/solution.md)

The M5 Forecasting competition challenged participants to predict hierarchical retail sales with high granularity, emphasizing both point accuracy and probabilistic uncertainty estimation. Winning approaches largely diverged between tailored statistical state-space models for interpretability and scalable machine learning pipelines blending tree-based ensembles (LightGBM) with deep learning architectures (DeepAR, LSTMs, Keras). Across the board, success hinged on rigorous hierarchical aggregation, custom trend removal, quantile regression strategies, and robust local cross-validation schemes that prioritized stability over public leaderboard volatility.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_allunia-m5-sales-uncertainty-prediction](notebooks/votes_02_allunia-m5-sales-uncertainty-prediction/m5-sales-uncertainty-prediction.ipynb)
- [votes_03_ulrich07-quantile-regression-with-keras](notebooks/votes_03_ulrich07-quantile-regression-with-keras/quantile-regression-with-keras.ipynb)
- [votes_04_kneroma-from-point-to-uncertainty-prediction](notebooks/votes_04_kneroma-from-point-to-uncertainty-prediction/from-point-to-uncertainty-prediction.ipynb)
- [votes_05_szmnkrisz97-point-to-uncertainty-different-ranges-per-level](notebooks/votes_05_szmnkrisz97-point-to-uncertainty-different-ranges-per-level/point-to-uncertainty-different-ranges-per-level.ipynb)
- [votes_06_timib1203-time-series-clustering-for-forecasting-preparation](notebooks/votes_06_timib1203-time-series-clustering-for-forecasting-preparation/time-series-clustering-for-forecasting-preparation.ipynb)
- [votes_07_kamalnaithani-m5uncertainity-score](notebooks/votes_07_kamalnaithani-m5uncertainity-score/m5uncertainity-score.ipynb)
- [votes_08_ulrich07-do-not-write-off-rnn-cnn](notebooks/votes_08_ulrich07-do-not-write-off-rnn-cnn/do-not-write-off-rnn-cnn.ipynb)
- [votes_09_rohanrao-m5-the-weighing-scale](notebooks/votes_09_rohanrao-m5-the-weighing-scale/m5-the-weighing-scale.ipynb)
- [votes_10_robertburbidge-lightgbm-poisson-w-scaled-pinball-loss](notebooks/votes_10_robertburbidge-lightgbm-poisson-w-scaled-pinball-loss/lightgbm-poisson-w-scaled-pinball-loss.ipynb)

The community's top-voted notebooks focus on probabilistic and quantile forecasting for the M5 competition, emphasizing hierarchical time series aggregation, custom loss implementations, and memory-efficient preprocessing. Authors explore diverse architectures ranging from naive baselines and Prophet to custom Keras/PyTorch neural networks and LightGBM, while also demonstrating post-processing techniques to convert point forecasts into uncertainty intervals without retraining.
