# Child Mind Institute — Problematic Internet Use (2024)

**Modality:** time_series · **Task:** classification · **Metric:** other · **Domain:** mental_health · **Prize:** $60,000 · **Teams:** 3,559

This competition required predicting mental health outcomes using complex, noisy time-series sensor and demographic data. Winning solutions utilized robust tree-based ensembles like LightGBM and XGBoost, emphasizing rigorous cross-validation and domain-aware imputation over model complexity. The most critical technical insight was stabilizing the CV-to-leaderboard relationship through multi-seed averaging and explicit post-training threshold optimization.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [mental_health](../../by_domain/mental_health.md) · [2024](../../by_year/2024.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_106](solutions/rank_106/solution.md)
- [rank_16](solutions/rank_16/solution.md)

This competition focused on predicting health-related outcomes from complex, noisy sensor and demographic data, with winning approaches prioritizing robust validation and careful target handling over complex modeling. Top solutions consistently leveraged tree-based ensembles (LightGBM, XGBoost, CatBoost) alongside rigorous cross-validation strategies and explicit, domain-aware missing value imputation. Success hinged on stabilizing the CV-to-leaderboard relationship through techniques like repeated stratified folds, multi-seed averaging, and direct training-data threshold tuning.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ichigoe-lb0-494-with-tabnet](notebooks/votes_01_ichigoe-lb0-494-with-tabnet/lb0-494-with-tabnet.ipynb)
- [votes_02_batprem-cmi-tuning-ensemble-of-solutions](notebooks/votes_02_batprem-cmi-tuning-ensemble-of-solutions/cmi-tuning-ensemble-of-solutions.ipynb)
- [votes_03_cchangyyy-0-494-notebook](notebooks/votes_03_cchangyyy-0-494-notebook/0-494-notebook.ipynb)
- [votes_04_abdmental01-cmi-best-single-model](notebooks/votes_04_abdmental01-cmi-best-single-model/cmi-best-single-model.ipynb)
- [votes_05_antoninadolgorukova-cmi-piu-features-eda](notebooks/votes_05_antoninadolgorukova-cmi-piu-features-eda/cmi-piu-features-eda.ipynb)
- [votes_06_hideyukizushi-cmi-reproducible-results-fixseed-lgb-cpu-lb-492](notebooks/votes_06_hideyukizushi-cmi-reproducible-results-fixseed-lgb-cpu-lb-492/cmi-reproducible-results-fixseed-lgb-cpu-lb-492.ipynb)
- [votes_07_shodaifuruya-lb-497-multi-model-feature-importance-analysis](notebooks/votes_07_shodaifuruya-lb-497-multi-model-feature-importance-analysis/lb-497-multi-model-feature-importance-analysis.ipynb)
- [votes_08_vitalykudelya-cmi-issues-with-the-metric-and-baseline](notebooks/votes_08_vitalykudelya-cmi-issues-with-the-metric-and-baseline/cmi-issues-with-the-metric-and-baseline.ipynb)
- [votes_09_kuosys-cmi-reproducible-results-fixseed-lgb-cpu-lb-494](notebooks/votes_09_kuosys-cmi-reproducible-results-fixseed-lgb-cpu-lb-494/cmi-reproducible-results-fixseed-lgb-cpu-lb-494.ipynb)
- [votes_10_cchangyyy-lb-0-482-beginner-friendly-notebook](notebooks/votes_10_cchangyyy-lb-0-482-beginner-friendly-notebook/lb-0-482-beginner-friendly-notebook.ipynb)

The community's top-voted notebooks primarily focus on establishing robust baselines and advanced ensembling strategies for ordinal regression, heavily leveraging gradient boosting models alongside TabNet. A consistent theme across submissions is the compression of high-dimensional actigraphy time-series data into tabular features using statistical summaries or custom PyTorch autoencoders. Additionally, several analyses critically examine the Quadratic Weighted Kappa metric, demonstrating how post-training threshold optimization and careful data cleaning significantly impact leaderboard performance.
