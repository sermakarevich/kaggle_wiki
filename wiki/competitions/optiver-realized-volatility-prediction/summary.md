# Optiver Realized Volatility Prediction (2021)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** finance · **Prize:** $100,000 · **Teams:** 3,852

This competition required predicting short-term financial volatility using high-frequency orderbook and trade data. Winning solutions combined diverse modeling techniques, such as CNNs, tree ensembles, and nearest-neighbor aggregation, within robust cross-validation frameworks. The most critical technical insight was prioritizing the derivation of highly predictive market microstructure features and ensuring rigorous temporal alignment to prevent data leakage.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2021](../../by_year/2021.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_xx_275185](solutions/rank_xx_275185/solution.md)

This competition focused on predicting short-term financial volatility using high-frequency orderbook and trade data, where success hinged on reconstructing temporal sequences and engineering highly predictive market microstructure features. Top approaches combined rigorous temporal alignment and adversarial validation with diverse modeling strategies, ranging from nearest-neighbor aggregation and tree-based ensembles to specialized architectures like 1D-CNNs and Graph Neural Networks. Ultimately, the winning pipelines prioritized robust feature derivation over complex model tuning, leveraging cross-sectional and temporal similarity alongside careful ensembling to secure top leaderboard positions.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jiashenliu-introduction-to-financial-concepts-and-data](notebooks/votes_01_jiashenliu-introduction-to-financial-concepts-and-data/introduction-to-financial-concepts-and-data.ipynb)
- [votes_02_alexioslyon-lgbm-baseline](notebooks/votes_02_alexioslyon-lgbm-baseline/lgbm-baseline.ipynb)
- [votes_03_nyanpn-1st-place-public-2nd-place-solution](notebooks/votes_03_nyanpn-1st-place-public-2nd-place-solution/1st-place-public-2nd-place-solution.ipynb)
- [votes_04_tommy1028-lightgbm-starter-with-feature-engineering-idea](notebooks/votes_04_tommy1028-lightgbm-starter-with-feature-engineering-idea/lightgbm-starter-with-feature-engineering-idea.ipynb)
- [votes_05_ragnar123-optiver-realized-volatility-lgbm-baseline](notebooks/votes_05_ragnar123-optiver-realized-volatility-lgbm-baseline/optiver-realized-volatility-lgbm-baseline.ipynb)
- [votes_06_shivansh002-hit-and-trial-2](notebooks/votes_06_shivansh002-hit-and-trial-2/hit-and-trial-2.ipynb)
- [votes_07_monolith0456-2xlgbm-fnn-ensemble](notebooks/votes_07_monolith0456-2xlgbm-fnn-ensemble/2xlgbm-fnn-ensemble.ipynb)
- [votes_08_datafan07-optiver-volatility-predictions-using-tabnet](notebooks/votes_08_datafan07-optiver-volatility-predictions-using-tabnet/optiver-volatility-predictions-using-tabnet.ipynb)
- [votes_09_realtimshady-2lgbm-2nn](notebooks/votes_09_realtimshady-2lgbm-2nn/2lgbm-2nn.ipynb)
- [votes_10_mayangrui-lgbm-ffnn](notebooks/votes_10_mayangrui-lgbm-ffnn/lgbm-ffnn.ipynb)

The community's top notebooks primarily focus on establishing robust baselines and advanced feature engineering pipelines for high-frequency financial order book and trade data. They extensively utilize windowed aggregations, correlation-based stock clustering, and nearest-neighbor techniques to capture temporal and cross-sectional market dynamics. Architecturally, the solutions converge on hybrid ensembles of LightGBM, custom neural networks (FFNN, CNN, MLP), and TabNet, all optimized with custom RMSPE loss functions and carefully designed cross-validation strategies to prevent data leakage.
