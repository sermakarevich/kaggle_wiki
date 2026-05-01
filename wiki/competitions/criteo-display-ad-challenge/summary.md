# Display Advertising Challenge (2014)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** ads_ctr · **Prize:** $16,000 · **Teams:** 717

This competition was a tabular classification task focused on predicting display advertising click-through rates. Winning approaches combined scalable gradient boosting and lightweight factorization models with modern deep learning architectures like DeepFM and DLRM. The most critical technical insight is that computational frugality and robust feature engineering for high-cardinality data were paramount, often outweighing the need for maximum model complexity.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [ads_ctr](../../by_domain/ads_ctr.md) · [2014](../../by_year/2014.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_03](solutions/rank_03/solution.md)
- [rank_xx_10322](solutions/rank_xx_10322/solution.md)
- [rank_xx_10555](solutions/rank_xx_10555/solution.md)
- [rank_xx_9583](solutions/rank_xx_9583/solution.md)

The competition appears to prioritize memory efficiency and scalable modeling, with top approaches favoring lightweight linear and factorization models alongside fast gradient boosting and online learning libraries. Winning strategies emphasize computational frugality and direct feature utilization, suggesting a dataset where sparse or high-dimensional tabular data benefits from optimized, interpretable algorithms rather than complex deep learning architectures. The reliance on fast, memory-conscious libraries indicates that feature engineering and data representation likely played a more critical role than model complexity.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_egordm-deep-learning-recommendation-model-dlrm](notebooks/votes_01_egordm-deep-learning-recommendation-model-dlrm/deep-learning-recommendation-model-dlrm.ipynb)
- [votes_02_lee71053311-lgbm-categorical-encoder-optuna-ensemble-0-46](notebooks/votes_02_lee71053311-lgbm-categorical-encoder-optuna-ensemble-0-46/lgbm-categorical-encoder-optuna-ensemble-0-46.ipynb)
- [votes_03_leejunseok97-deepfm-criteo-pytorch](notebooks/votes_03_leejunseok97-deepfm-criteo-pytorch/deepfm-criteo-pytorch.ipynb)
- [votes_04_aichabokbot-encoding-high-cardinality-categorical-features](notebooks/votes_04_aichabokbot-encoding-high-cardinality-categorical-features/encoding-high-cardinality-categorical-features.ipynb)
- [votes_05_anhluyendo-dlrm-pytorch-gpu](notebooks/votes_05_anhluyendo-dlrm-pytorch-gpu/dlrm-pytorch-gpu.ipynb)
- [votes_06_samuelswandipass3-deep-learning-recommendation-model-dlrm](notebooks/votes_06_samuelswandipass3-deep-learning-recommendation-model-dlrm/deep-learning-recommendation-model-dlrm.ipynb)
- [votes_07_giusepperuggeri96-deep-learning-recommendation-model-dlrm](notebooks/votes_07_giusepperuggeri96-deep-learning-recommendation-model-dlrm/deep-learning-recommendation-model-dlrm.ipynb)

The top-voted notebooks collectively focus on building and optimizing recommendation system baselines for the Criteo dataset, with a strong emphasis on implementing deep learning architectures like DLRM and DeepFM alongside efficient tree-based pipelines. They extensively cover preprocessing strategies for mixed tabular data, particularly high-cardinality categorical encoding and dense feature scaling, while providing practical guidance on memory management, temporal data splitting, and hyperparameter tuning. The community's approach bridges traditional tabular ML with modern embedding-based deep learning, highlighting both architectural design and robust training workflows.
