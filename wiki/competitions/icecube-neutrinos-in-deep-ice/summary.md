# IceCube - Neutrinos in Deep Ice (2023)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** astronomy · **Prize:** $50,000 · **Teams:** 812

The competition required predicting neutrino arrival directions from sparse, variable-length pulse sequences recorded in deep ice. Winning solutions utilized hybrid architectures combining Graph Neural Networks and Transformers, incorporating specialized spherical losses and dynamic sequence handling. Success was ultimately driven by advanced ensembling techniques, such as MLP stacking and confidence-weighted blending, rather than solely relying on manual feature engineering.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [astronomy](../../by_domain/astronomy.md) · [2023](../../by_year/2023.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This IceCube neutrino direction prediction competition demanded robust handling of sparse, variable-length pulse sequences and spherical coordinate targets. Winning approaches converged on hybrid architectures combining Graph Neural Networks (GNNs) and Transformers, leveraging specialized spherical losses and dynamic sequence bucketing to manage computational constraints. Success ultimately hinged on advanced ensembling techniques—such as MLP stacking, gradient boosting, and confidence-weighted blending—rather than manual feature engineering alone.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_rasmusrse-graphnet-baseline-submission](notebooks/votes_01_rasmusrse-graphnet-baseline-submission/graphnet-baseline-submission.ipynb)
- [votes_02_rsmits-tensorflow-lstm-model-inference](notebooks/votes_02_rsmits-tensorflow-lstm-model-inference/tensorflow-lstm-model-inference.ipynb)
- [votes_03_shlomoron-icecube-eda-pca-baseline-cv-1-23-lb-1-218](notebooks/votes_03_shlomoron-icecube-eda-pca-baseline-cv-1-23-lb-1-218/icecube-eda-pca-baseline-cv-1-23-lb-1-218.ipynb)
- [votes_04_roberthatch-lb-1-183-lightning-fast-baseline-with-polars](notebooks/votes_04_roberthatch-lb-1-183-lightning-fast-baseline-with-polars/lb-1-183-lightning-fast-baseline-with-polars.ipynb)
- [votes_05_dschettler8845-ndi-let-s-learn-together-eli5-and-eda](notebooks/votes_05_dschettler8845-ndi-let-s-learn-together-eli5-and-eda/ndi-let-s-learn-together-eli5-and-eda.ipynb)
- [votes_06_rasmusrse-graphnet-example](notebooks/votes_06_rasmusrse-graphnet-example/graphnet-example.ipynb)
- [votes_08_rsmits-tensorflow-lstm-model-training-tpu](notebooks/votes_08_rsmits-tensorflow-lstm-model-training-tpu/tensorflow-lstm-model-training-tpu.ipynb)
- [votes_09_jirkaborovec-icecube-neutrino-fitting-3d-points-cloud](notebooks/votes_09_jirkaborovec-icecube-neutrino-fitting-3d-points-cloud/icecube-neutrino-fitting-3d-points-cloud.ipynb)
- [votes_10_seungmoklee-3-lstms-with-data-picking-and-shifting](notebooks/votes_10_seungmoklee-3-lstms-with-data-picking-and-shifting/3-lstms-with-data-picking-and-shifting.ipynb)

The community's top-voted notebooks primarily focus on establishing strong geometric and rule-based baselines, followed by deep learning implementations using Graph Neural Networks (GNNs) and Recurrent Neural Networks (RNNs) for directional regression. Contributors heavily emphasize physics-aware feature engineering, memory-efficient data handling (SQLite, Polars, chunking), and spherical coordinate transformations to accurately predict neutrino azimuth and zenith angles. Ensemble strategies and test-time augmentation are frequently leveraged to stabilize predictions and push leaderboard scores.
