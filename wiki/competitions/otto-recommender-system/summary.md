# OTTO – Multi-Objective Recommender System (2022)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** retail_e-commerce · **Prize:** $30,000 · **Teams:** 2,574

The OTTO competition required building a session-based recommender system for e-commerce, focusing on high-recall candidate generation followed by precise reranking. Winning solutions implemented a two-stage pipeline, utilizing co-visitation matrices or item embeddings for candidates, and then ranking them with tree-based models or GNNs. Success hinged on aggressive feature engineering, strategic loss scaling to counteract popularity bias, and sophisticated ensembling techniques.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [retail_e-commerce](../../by_domain/retail_e-commerce.md) · [2022](../../by_year/2022.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_20](solutions/rank_20/solution.md)

The Otto Recommender System competition focused on building high-recall candidate generators and precise rerankers for session-based e-commerce recommendations. Winning approaches consistently adopted a two-stage pipeline: generating candidate aids via co-visitation matrices, item embeddings, or rule-based graphs, followed by ranking them with tree-based models (LightGBM/CatBoost/XGBoost) or graph neural networks. Success heavily relied on aggressive feature engineering, strategic loss scaling to mitigate popularity bias, and sophisticated ensembling techniques like rank blending and logit calibration.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_cdeotte-candidate-rerank-model-lb-0-575](notebooks/votes_01_cdeotte-candidate-rerank-model-lb-0-575/candidate-rerank-model-lb-0-575.ipynb)
- [votes_02_edwardcrookenden-otto-getting-started-eda-baseline](notebooks/votes_02_edwardcrookenden-otto-getting-started-eda-baseline/otto-getting-started-eda-baseline.ipynb)
- [votes_03_karakasatarik-0-578-ensemble-of-public-notebooks](notebooks/votes_03_karakasatarik-0-578-ensemble-of-public-notebooks/0-578-ensemble-of-public-notebooks.ipynb)
- [votes_04_vslaykovsky-co-visitation-matrix](notebooks/votes_04_vslaykovsky-co-visitation-matrix/co-visitation-matrix.ipynb)
- [votes_05_utm529fg-otto-tuning-candidate-rerank-model-lb-0-577](notebooks/votes_05_utm529fg-otto-tuning-candidate-rerank-model-lb-0-577/otto-tuning-candidate-rerank-model-lb-0-577.ipynb)
- [votes_06_cdeotte-compute-validation-score-cv-565](notebooks/votes_06_cdeotte-compute-validation-score-cv-565/compute-validation-score-cv-565.ipynb)
- [votes_07_radek1-word2vec-how-to-training-and-submission](notebooks/votes_07_radek1-word2vec-how-to-training-and-submission/word2vec-how-to-training-and-submission.ipynb)
- [votes_08_tuongkhang-otto-pipeline2-lb-0-576](notebooks/votes_08_tuongkhang-otto-pipeline2-lb-0-576/otto-pipeline2-lb-0-576.ipynb)
- [votes_09_radek1-polars-proof-of-concept-lgbm-ranker](notebooks/votes_09_radek1-polars-proof-of-concept-lgbm-ranker/polars-proof-of-concept-lgbm-ranker.ipynb)
- [votes_10_radek1-training-an-xgboost-ranker-on-the-gpu](notebooks/votes_10_radek1-training-an-xgboost-ranker-on-the-gpu/training-an-xgboost-ranker-on-the-gpu.ipynb)

The top-voted notebooks for this recommendation competition predominantly focus on heuristic baselines leveraging GPU-accelerated co-visitation matrices and session-based feature engineering. They demonstrate how deterministic reranking rules, type-specific weighting, and temporal decay effectively capture user intent without complex neural architectures. Additionally, the community explores advanced ranking models (LightGBM, XGBoost), Word2Vec for candidate generation, and simple voting ensembles to boost leaderboard performance.
