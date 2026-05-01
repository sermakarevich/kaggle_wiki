# NFL Big Data Bowl 2026 - Prediction (2025)

**Modality:** time_series · **Task:** forecasting · **Metric:** other · **Domain:** sports_analytics · **Prize:** $50,000 · **Teams:** 1,899

This competition required forecasting NFL player movement and performance using raw tracking and play-by-play data. Winning solutions combined custom spatio-temporal sequence models (Transformers/RNNs) with extensive geometric feature engineering and physics-aware augmentations. The critical insight is that robust performance relies on combining deterministic geometric baselines with residual learning approaches and diverse ensemble strategies.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2025](../../by_year/2025.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_19](solutions/rank_19/solution.md)
- [rank_24](solutions/rank_24/solution.md)
- [rank_33](solutions/rank_33/solution.md)
- [rank_xx_651652](solutions/rank_xx_651652/solution.md)

This competition focused on predicting NFL player trajectories using raw tracking and play-by-play data, with top solutions emphasizing spatio-temporal sequence modeling and robust uncertainty handling. Winning approaches consistently combined custom transformer or RNN-based architectures with extensive geometric/kinematic feature engineering, physics-aware augmentations, and sophisticated ensemble strategies that prioritized diversity and complementary error patterns over simple averaging.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sohier-nfl-2026-demo-submission](notebooks/votes_01_sohier-nfl-2026-demo-submission/nfl-2026-demo-submission.ipynb)
- [votes_02_goose666-ensemble-mymodell](notebooks/votes_02_goose666-ensemble-mymodell/ensemble-mymodell.ipynb)
- [votes_03_hiwe0305-nfl-big-data-baseline](notebooks/votes_03_hiwe0305-nfl-big-data-baseline/nfl-big-data-baseline.ipynb)
- [votes_04_pankajiitr-nfl-big-data-bowl-2026-geometry-gnn](notebooks/votes_04_pankajiitr-nfl-big-data-bowl-2026-geometry-gnn/nfl-big-data-bowl-2026-geometry-gnn.ipynb)
- [votes_05_goose666-1105sucess-infer](notebooks/votes_05_goose666-1105sucess-infer/1105sucess-infer.ipynb)
- [votes_06_ryanadamsai-nfl-big-data-bowl-geometric-gnn-lb-586](notebooks/votes_06_ryanadamsai-nfl-big-data-bowl-geometric-gnn-lb-586/nfl-big-data-bowl-geometric-gnn-lb-586.ipynb)
- [votes_07_pankajiitr-ensemble-nfl-big-data-bowl-2026-v1](notebooks/votes_07_pankajiitr-ensemble-nfl-big-data-bowl-2026-v1/ensemble-nfl-big-data-bowl-2026-v1.ipynb)
- [votes_08_mango789-nfl2026-submission](notebooks/votes_08_mango789-nfl2026-submission/nfl2026-submission.ipynb)
- [votes_09_chengzhijiang-nfl2026-prediction-lb0-584-before-adding-eval-api](notebooks/votes_09_chengzhijiang-nfl2026-prediction-lb0-584-before-adding-eval-api/nfl2026-prediction-lb0-584-before-adding-eval-api.ipynb)
- [votes_10_pankajiitr-nfl-2026-3-models](notebooks/votes_10_pankajiitr-nfl-2026-3-models/nfl-2026-3-models.ipynb)

The community's top-voted notebooks primarily focus on building robust trajectory prediction pipelines that combine deterministic geometric baselines with residual learning approaches. They heavily emphasize extensive hand-crafted feature engineering (GNN-lite embeddings, route clustering, temporal lags) and custom PyTorch architectures like Transformers and GRUs, alongside production-ready inference boilerplates and multi-fold ensembling strategies.
