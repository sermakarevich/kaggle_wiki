# MABe Challenge - Social Action Recognition in Mice (2025)

**Modality:** time_series · **Task:** classification · **Metric:** other · **Domain:** biology · **Prize:** $50,000 · **Teams:** 1,412

The MABe Challenge required classifying social actions in mice across diverse, inconsistent laboratory environments. Winning solutions combined hybrid deep learning architectures (CNNs, Transformers, LSTMs) with gradient boosting, focusing on multi-scale temporal modeling and pairwise keypoint interactions. The critical technical insight was achieving robust cross-lab transfer by developing invariant feature engineering and implementing sophisticated ensembling strategies.

---

**Tags:** [time_series](../../by_modality/time_series.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [biology](../../by_domain/biology.md) · [2025](../../by_year/2025.md)
**Models:** [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_xx_609063](solutions/rank_xx_609063/solution.md)

This competition focused on recognizing social actions in mice across heterogeneous laboratory environments, requiring robust handling of inconsistent tracking data, varying frame rates, and lab-specific arena geometries. Winning approaches predominantly combined extensive cross-lab feature standardization with hybrid architectures (CNNs, Transformers, LSTMs, and gradient boosting), leveraging multi-scale temporal modeling, pairwise keypoint interactions, and rigorous threshold calibration. Success hinged on maximizing cross-lab transfer through invariant feature engineering, stratified validation schemes, and sophisticated ensembling strategies that balanced model diversity with metric-aligned loss optimization.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ravaghi-social-action-recognition-in-mice-xgboost](notebooks/votes_01_ravaghi-social-action-recognition-in-mice-xgboost/social-action-recognition-in-mice-xgboost.ipynb)
- [votes_02_mattiaangeli-mabe-extra-trees-gpu](notebooks/votes_02_mattiaangeli-mabe-extra-trees-gpu/mabe-extra-trees-gpu.ipynb)
- [votes_03_ambrosm-mabe-nearest-neighbors-the-original](notebooks/votes_03_ambrosm-mabe-nearest-neighbors-the-original/mabe-nearest-neighbors-the-original.ipynb)
- [votes_04_ravaghi-social-action-recognition-in-mice-ensemble](notebooks/votes_04_ravaghi-social-action-recognition-in-mice-ensemble/social-action-recognition-in-mice-ensemble.ipynb)
- [votes_05_kerta27-mabe-lgb-xgb-catboost](notebooks/votes_05_kerta27-mabe-lgb-xgb-catboost/mabe-lgb-xgb-catboost.ipynb)
- [votes_06_mattiaangeli-maybe-remix-fps-corrected-v2](notebooks/votes_06_mattiaangeli-maybe-remix-fps-corrected-v2/maybe-remix-fps-corrected-v2.ipynb)
- [votes_07_hutch1221-mabe-starter-inference-ja](notebooks/votes_07_hutch1221-mabe-starter-inference-ja/mabe-starter-inference-ja.ipynb)
- [votes_08_taylorsamarel-v2-mabe-remix](notebooks/votes_08_taylorsamarel-v2-mabe-remix/v2-mabe-remix.ipynb)
- [votes_09_ambrosm-mabe-eda-which-makes-sense](notebooks/votes_09_ambrosm-mabe-eda-which-makes-sense/mabe-eda-which-makes-sense.ipynb)
- [votes_10_taylorsamarel-mabe-challenge-eda-starter-model](notebooks/votes_10_taylorsamarel-mabe-challenge-eda-starter-model/mabe-challenge-eda-starter-model.ipynb)

The community's top notebooks primarily focus on robust baseline pipelines and extensive exploratory data analysis for the MABe mouse behavior detection challenge. A strong emphasis is placed on FPS-aware temporal feature engineering, memory-efficient data processing, and training per-action binary classifiers using tree-based models like LightGBM, XGBoost, and CatBoost. Advanced techniques include Optuna-optimized ensemble weighting, adaptive probability thresholding, and rigorous post-processing to convert noisy frame-level predictions into clean action segments.
