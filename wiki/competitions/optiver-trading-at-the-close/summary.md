# Optiver - Trading at the Close (2023)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** finance · **Prize:** $100,000 · **Teams:** 4,436

This competition required predicting realized volatility using high-frequency order book data, demanding robust time-series modeling. Winning solutions utilized online learning, strict feature engineering, and hybrid ensembles combining gradient boosting with sequence models. The most critical technical insight is the necessity of time-based cross-validation and post-processing techniques to stabilize predictions against the evaluation metric's extreme instability.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2023](../../by_year/2023.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_xx_442021](solutions/rank_xx_442021/solution.md)
- [rank_xx_462639](solutions/rank_xx_462639/solution.md)

This Optiver financial trading competition required participants to predict realized volatility using high-frequency order book data, where winning approaches heavily favored online learning, strict feature selection, and hybrid ensembles of gradient boosting trees and sequence models. Successful pipelines consistently leveraged time-based splits, deviation-based feature engineering, and metric-stabilizing post-processing techniques to navigate the extreme instability of the evaluation metric and tight inference constraints.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sohier-optiver-2023-basic-submission-demo](notebooks/votes_01_sohier-optiver-2023-basic-submission-demo/optiver-2023-basic-submission-demo.ipynb)
- [votes_02_yuanzhezhou-baseline-lgb-xgb-and-catboost](notebooks/votes_02_yuanzhezhou-baseline-lgb-xgb-and-catboost/baseline-lgb-xgb-and-catboost.ipynb)
- [votes_03_tomforbes-optiver-trading-at-the-close-introduction](notebooks/votes_03_tomforbes-optiver-trading-at-the-close-introduction/optiver-trading-at-the-close-introduction.ipynb)
- [votes_04_ravi20076-optiver-baseline-models](notebooks/votes_04_ravi20076-optiver-baseline-models/optiver-baseline-models.ipynb)
- [votes_05_kononenko-tuned-lgbm-best-public-score](notebooks/votes_05_kononenko-tuned-lgbm-best-public-score/tuned-lgbm-best-public-score.ipynb)
- [votes_06_verracodeguacas-orthogonal-microstructural-learning-via-polytope](notebooks/votes_06_verracodeguacas-orthogonal-microstructural-learning-via-polytope/orthogonal-microstructural-learning-via-polytope.ipynb)
- [votes_07_lblhandsome-optiver-robust-best-single-model](notebooks/votes_07_lblhandsome-optiver-robust-best-single-model/optiver-robust-best-single-model.ipynb)
- [votes_08_peizhengwang-best-public-score](notebooks/votes_08_peizhengwang-best-public-score/best-public-score.ipynb)
- [votes_09_siddhvr-optiver-trading-at-the-close-sub](notebooks/votes_09_siddhvr-optiver-trading-at-the-close-sub/optiver-trading-at-the-close-sub.ipynb)
- [votes_10_verracodeguacas-xgboost-lightgbm-order-book-fusion-cpu](notebooks/votes_10_verracodeguacas-xgboost-lightgbm-order-book-fusion-cpu/xgboost-lightgbm-order-book-fusion-cpu.ipynb)

The community's top-voted notebooks primarily focus on establishing robust baseline pipelines for the Optiver trading competition, heavily leveraging gradient boosting frameworks like LightGBM, XGBoost, and CatBoost. A strong emphasis is placed on domain-specific microstructure feature engineering, strict temporal cross-validation to prevent leakage, and aggressive memory optimization to handle large order book datasets. Many entries also detail submission workflows, post-processing techniques like zero-sum normalization, and strategies for rapid model prototyping and ensembling.
