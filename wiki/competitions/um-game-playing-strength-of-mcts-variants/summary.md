# UM - Game-Playing Strength of MCTS Variants (2024)

**Modality:** tabular · **Task:** regression · **Metric:** mse · **Domain:** board_games · **Prize:** $50,000 · **Teams:** 1,608

This competition required predicting game balance and agent utility using tabular match data and rule descriptions. Winning solutions combined gradient boosting models with custom neural networks, leveraging MCTS-derived features and complex stacking pipelines. The most critical technical insight was the necessity of robust, group-based cross-validation and extensive symmetry-based data augmentation to prevent data leakage and ensure generalization across unseen game rulesets.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [mse](../../by_metric/mse.md) · [board_games](../../by_domain/board_games.md) · [2024](../../by_year/2024.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)

This competition focused on predicting game balance and agent utility from tabular match data and rule descriptions, where winning approaches heavily relied on robust cross-validation management, extensive symmetry-based data augmentation, and strategic post-processing. Top solutions consistently combined gradient boosting models (CatBoost, LightGBM) with custom neural networks or stacking pipelines, leveraging MCTS-derived features, distribution-matching scaling, and careful ensemble weight tuning to bridge the gap between validation and leaderboard performance.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_yunsuxiaozi-mcts-starter](notebooks/votes_01_yunsuxiaozi-mcts-starter/mcts-starter.ipynb)
- [votes_02_hideyukizushi-mcts-oof-predfe-pubnb-blending-lb-425](notebooks/votes_02_hideyukizushi-mcts-oof-predfe-pubnb-blending-lb-425/mcts-oof-predfe-pubnb-blending-lb-425.ipynb)
- [votes_03_inversion-mcts-variants-getting-started](notebooks/votes_03_inversion-mcts-variants-getting-started/mcts-variants-getting-started.ipynb)
- [votes_04_sohier-mcts-demo-submission](notebooks/votes_04_sohier-mcts-demo-submission/mcts-demo-submission.ipynb)
- [votes_05_andreasbis-mcts-oof-predictions-as-features](notebooks/votes_05_andreasbis-mcts-oof-predictions-as-features/mcts-oof-predictions-as-features.ipynb)
- [votes_06_ambrosm-mcts-eda-which-makes-sense](notebooks/votes_06_ambrosm-mcts-eda-which-makes-sense/mcts-eda-which-makes-sense.ipynb)
- [votes_07_yekenot-mcts-deeptables-nn](notebooks/votes_07_yekenot-mcts-deeptables-nn/mcts-deeptables-nn.ipynb)
- [votes_08_hideyukizushi-mcts-starter-train-inf-hpupd-lb-431](notebooks/votes_08_hideyukizushi-mcts-starter-train-inf-hpupd-lb-431/mcts-starter-train-inf-hpupd-lb-431.ipynb)
- [votes_09_bruceqdu-mcts-starter](notebooks/votes_09_bruceqdu-mcts-starter/mcts-starter.ipynb)
- [votes_10_andreasbis-mcts-lightgbm-baseline](notebooks/votes_10_andreasbis-mcts-lightgbm-baseline/mcts-lightgbm-baseline.ipynb)

The community's top-voted notebooks primarily establish robust baseline pipelines for predicting MCTS agent utility, heavily emphasizing group-based cross-validation to prevent leakage across unseen game rulesets. They showcase extensive feature engineering workflows that parse agent configuration strings, extract readability metrics from rule texts, and apply TF-IDF vectorization, alongside iterative model training using gradient boosting (CatBoost, LightGBM, XGBoost) and neural networks (DeepTables). Final submissions consistently rely on post-processing techniques like prediction clipping, scaling, and multi-model blending to optimize RMSE on the leaderboard.
