# Foursquare - Location Matching (2022)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** geospatial_matching · **Prize:** $25,000 · **Teams:** 1,079

This competition required multilingual Point of Interest and entity matching using tabular data, demanding multi-stage pipelines that combined geographic proximity, text similarity, and advanced modeling. Winning approaches leveraged gradient boosting models and transformer embeddings within complex pipelines, often utilizing graph algorithms for final match confirmation. The most critical insight was recognizing and exploiting severe train-test data leakage, making strategic data linkage, threshold tuning, and post-processing heuristics paramount.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [geospatial_matching](../../by_domain/geospatial_matching.md) · [2022](../../by_year/2022.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_16](solutions/rank_16/solution.md)
- [rank_xx_329472](solutions/rank_xx_329472/solution.md)

This competition focused on multilingual Point of Interest (POI) and entity matching, where winning approaches heavily relied on multi-stage pipelines combining candidate generation, feature engineering, and deep learning or gradient boosting models. A defining characteristic across top solutions was the exploitation of severe train-test data leakage, which shifted the focus from pure model architecture to strategic data linkage, threshold tuning, and post-processing heuristics. Successful submissions typically blended geographic proximity, text similarity, and transformer embeddings, often leveraging graph-based clustering or Union-Find algorithms to finalize matches.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ryotayoshinobu-foursquare-lightgbm-baseline](notebooks/votes_01_ryotayoshinobu-foursquare-lightgbm-baseline/foursquare-lightgbm-baseline.ipynb)
- [votes_02_nlztrk-public-0-861-pykakasi-radian-coordinates](notebooks/votes_02_nlztrk-public-0-861-pykakasi-radian-coordinates/public-0-861-pykakasi-radian-coordinates.ipynb)
- [votes_03_guoyonfan-binary-lgb-baseline-0-834](notebooks/votes_03_guoyonfan-binary-lgb-baseline-0-834/binary-lgb-baseline-0-834.ipynb)
- [votes_04_ragnar123-flm-xlmroberta-inference-baseline](notebooks/votes_04_ragnar123-flm-xlmroberta-inference-baseline/flm-xlmroberta-inference-baseline.ipynb)
- [votes_05_felipefonte99-foursquare-lgb-catboost](notebooks/votes_05_felipefonte99-foursquare-lgb-catboost/foursquare-lgb-catboost.ipynb)
- [votes_06_guoyonfan-training-data-for-binary-lgb-baseline-0-834](notebooks/votes_06_guoyonfan-training-data-for-binary-lgb-baseline-0-834/training-data-for-binary-lgb-baseline-0-834.ipynb)
- [votes_07_zakopur0-foursquare-catboost-baseline](notebooks/votes_07_zakopur0-foursquare-catboost-baseline/foursquare-catboost-baseline.ipynb)
- [votes_08_guoyonfan-improved-binary-lgb-baseline-0-839](notebooks/votes_08_guoyonfan-improved-binary-lgb-baseline-0-839/improved-binary-lgb-baseline-0-839.ipynb)
- [votes_09_edwintyh-foursquare-starter-eda](notebooks/votes_09_edwintyh-foursquare-starter-eda/foursquare-starter-eda.ipynb)
- [votes_10_aerdem4-foursquare-rapids-xgb-inference](notebooks/votes_10_aerdem4-foursquare-rapids-xgb-inference/foursquare-rapids-xgb-inference.ipynb)

The community's top notebooks for the Foursquare Location Matching competition focus on constructing robust baseline pipelines that combine geographic candidate generation with extensive text similarity features. Authors heavily leverage pre-trained tree-based models (LightGBM, CatBoost, XGBoost) and hybrid transformer architectures, emphasizing memory-efficient chunking, rigorous string matching metrics, and symmetric post-processing to ensure consistent bidirectional matches. A few notebooks also provide foundational EDA and GPU-accelerated inference techniques to handle large-scale spatial and textual data.
