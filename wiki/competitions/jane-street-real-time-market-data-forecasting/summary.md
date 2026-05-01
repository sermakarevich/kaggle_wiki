# Jane Street Real-Time Market Data Forecasting (2024)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** finance · **Prize:** $120,000 · **Teams:** 3,757

This competition required forecasting non-stationary, real-time financial market data using tabular time-series inputs. Winning solutions universally adopted deep learning architectures combined with online learning pipelines to adapt to continuous distribution shifts during inference. Success critically depended on robust ensembling, high-performance data handling (e.g., Polars), and managing strict latency constraints.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2024](../../by_year/2024.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_08](solutions/rank_08/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_17](solutions/rank_17/solution.md)
- [rank_26](solutions/rank_26/solution.md)
- [rank_xx_547060](solutions/rank_xx_547060/solution.md)
- [rank_xx_550849](solutions/rank_xx_550849/solution.md)

This competition focused on real-time financial market forecasting using non-stationary tabular time-series data, where traditional baselines quickly plateaued. Winning approaches universally pivoted to deep learning architectures, heavily leveraging online learning pipelines to adapt to distribution shifts during inference. Success hinged on meticulous data normalization, strategic feature engineering, and robust ensembling strategies tailored to strict latency constraints.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ryanholbrook-jane-street-rmf-demo-submission](notebooks/votes_01_ryanholbrook-jane-street-rmf-demo-submission/jane-street-rmf-demo-submission.ipynb)
- [votes_02_yuanzhezhou-jane-street-baseline-lgb-xgb-and-catboost](notebooks/votes_02_yuanzhezhou-jane-street-baseline-lgb-xgb-and-catboost/jane-street-baseline-lgb-xgb-and-catboost.ipynb)
- [votes_03_voix97-jane-street-rmf-inference-nn-xgb](notebooks/votes_03_voix97-jane-street-rmf-inference-nn-xgb/jane-street-rmf-inference-nn-xgb.ipynb)
- [votes_04_yongsukprasertsuk-0-008-js-rmf-ensemble-xgb-nn-tabm-ridge](notebooks/votes_04_yongsukprasertsuk-0-008-js-rmf-ensemble-xgb-nn-tabm-ridge/0-008-js-rmf-ensemble-xgb-nn-tabm-ridge.ipynb)
- [votes_05_allegich-jane-street-time-series-analysis-eda-ensemble](notebooks/votes_05_allegich-jane-street-time-series-analysis-eda-ensemble/jane-street-time-series-analysis-eda-ensemble.ipynb)
- [votes_06_yunsuxiaozi-js2024-starter](notebooks/votes_06_yunsuxiaozi-js2024-starter/js2024-starter.ipynb)
- [votes_07_motono0223-js24-preprocessing-create-lags](notebooks/votes_07_motono0223-js24-preprocessing-create-lags/js24-preprocessing-create-lags.ipynb)
- [votes_08_hideyukizushi-js-nn-xgb-ridge-pub-mytrain-weightblend-lb-0-0079](notebooks/votes_08_hideyukizushi-js-nn-xgb-ridge-pub-mytrain-weightblend-lb-0-0079/js-nn-xgb-ridge-pub-mytrain-weightblend-lb-0-0079.ipynb)
- [votes_09_voix97-jane-street-rmf-training-nn](notebooks/votes_09_voix97-jane-street-rmf-training-nn/jane-street-rmf-training-nn.ipynb)
- [votes_10_konstantinboyko-js-2024-v15-04-01-rmf-nn-starter-tabm-ridge](notebooks/votes_10_konstantinboyko-js-2024-v15-04-01-rmf-nn-starter-tabm-ridge/js-2024-v15-04-01-rmf-nn-starter-tabm-ridge.ipynb)

The community's top-voted notebooks for the Jane Street Real-Time Market Forecasting competition focus on production-ready inference pipelines, GPU-accelerated gradient boosting baselines, and complex weighted ensembles blending tree-based models, neural networks, and linear/tabular transformers. Contributors heavily emphasize strict latency constraints, Polars for high-performance data handling, temporal lag alignment, and output clipping to [-5, 5] to stabilize financial forecasting predictions.
