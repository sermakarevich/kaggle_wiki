# MITSUI&CO. Commodity Prediction Challenge (2025)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** finance · **Prize:** $100,000 · **Teams:** 1,711

This competition required forecasting volatile commodity prices and spreads over non-stationary time horizons where market dynamics were highly unstable. Winning solutions prioritized robustness and stability, utilizing methods ranging from conservative stacked tree ensembles to dynamic online-trained deep learning architectures. The most critical technical insight was the necessity of adaptive training strategies, rigorous temporal alignment, and deliberately underfitting to extreme noise to match private evaluation objectives.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [finance](../../by_domain/finance.md) · [2025](../../by_year/2025.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_15](solutions/rank_15/solution.md)

This competition focused on predicting volatile commodity prices and spreads over short, non-stationary time horizons, where market dynamics shifted rapidly and public validation metrics proved unreliable. Winning approaches diverged significantly in methodology but converged on prioritizing robustness and stability over complex signal extraction, ranging from conservative tree-based stacked ensembles and theoretically grounded regularized naive covariance methods to dynamic online-trained deep learning architectures. Ultimately, success hinged on adaptive training strategies, rigorous temporal alignment, and deliberately underfitting to extreme noise to align with private evaluation objectives.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_ravi20076-mitsui2025-lbprobe-v1](notebooks/votes_02_ravi20076-mitsui2025-lbprobe-v1/mitsui2025-lbprobe-v1.ipynb)
- [votes_03_yusuketogashi-leak-safe-3cv-shakedown-proof-pipeline](notebooks/votes_03_yusuketogashi-leak-safe-3cv-shakedown-proof-pipeline/leak-safe-3cv-shakedown-proof-pipeline.ipynb)
- [votes_04_yusuketogashi-mitsui-train-cv-predict](notebooks/votes_04_yusuketogashi-mitsui-train-cv-predict/mitsui-train-cv-predict.ipynb)
- [votes_05_codingloading-added-some-extra-features-that-s-it](notebooks/votes_05_codingloading-added-some-extra-features-that-s-it/added-some-extra-features-that-s-it.ipynb)
- [votes_06_sohier-mitsui-target-calculation-example](notebooks/votes_06_sohier-mitsui-target-calculation-example/mitsui-target-calculation-example.ipynb)
- [votes_07_yuanzhezhou-mitsui-co-baseline-train-infer](notebooks/votes_07_yuanzhezhou-mitsui-co-baseline-train-infer/mitsui-co-baseline-train-infer.ipynb)
- [votes_08_taylorsamarel-leaderboard-probing-with-prophet-and-more](notebooks/votes_08_taylorsamarel-leaderboard-probing-with-prophet-and-more/leaderboard-probing-with-prophet-and-more.ipynb)
- [votes_10_hengck23-lb0-456-no-leak-no-lag-no-date-mlp-list-rank-loss](notebooks/votes_10_hengck23-lb0-456-no-leak-no-lag-no-date-mlp-list-rank-loss/lb0-456-no-leak-no-lag-no-date-mlp-list-rank-loss.ipynb)

The top-voted notebooks primarily focus on establishing robust baseline pipelines for multi-target commodity regression, with a strong emphasis on preventing data leakage and handling chronological time-series splits. Contributors extensively explore gradient boosting frameworks, custom ranking losses, and financial feature engineering, while several high-profile notebooks dedicate significant effort to auditing public leaderboard integrity and standardizing Kaggle inference server workflows.
