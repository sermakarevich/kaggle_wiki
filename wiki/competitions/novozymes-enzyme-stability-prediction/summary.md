# Novozymes Enzyme Stability Prediction (2022)

**Modality:** text · **Task:** regression · **Metric:** other · **Domain:** biochemistry · **Prize:** $25,000 · **Teams:** 2,482

The competition required predicting the stability change of proteins following mutations using text-based sequence data. Top solutions combined graph neural networks operating on 3D structural representations with pre-trained sequence embeddings. The most critical insight was the successful integration of multiple, heterogeneous feature types—such as physics-based scores and evolutionary data—via careful ensembling and rank normalization.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [biochemistry](../../by_domain/biochemistry.md) · [2022](../../by_year/2022.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)

This competition focused on predicting protein mutation effects, with top solutions leveraging graph-based representations of 3D structures alongside pre-trained sequence embeddings. Winning approaches diverged between complex GNN architectures enriched with external scoring features and simpler ML ensembles stabilized by custom smoothing techniques. Ultimately, robust ensembling and careful mitigation of public/private leaderboard distribution shifts proved decisive for securing high ranks.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_dschettler8845-novo-esp-eli5-performant-approaches-lb-0-451](notebooks/votes_01_dschettler8845-novo-esp-eli5-performant-approaches-lb-0-451/novo-esp-eli5-performant-approaches-lb-0-451.ipynb)
- [votes_02_cdeotte-xgboost-5000-mutations-200-pdb-files-lb-0-410](notebooks/votes_02_cdeotte-xgboost-5000-mutations-200-pdb-files-lb-0-410/xgboost-5000-mutations-200-pdb-files-lb-0-410.ipynb)
- [votes_03_seyered-eda-novozymes-enzyme-stability](notebooks/votes_03_seyered-eda-novozymes-enzyme-stability/eda-novozymes-enzyme-stability.ipynb)
- [votes_04_cdeotte-difference-features-lb-0-600](notebooks/votes_04_cdeotte-difference-features-lb-0-600/difference-features-lb-0-600.ipynb)
- [votes_05_vslaykovsky-nesp-thermonet-v2](notebooks/votes_05_vslaykovsky-nesp-thermonet-v2/nesp-thermonet-v2.ipynb)
- [votes_06_vslaykovsky-nesp-thermonet](notebooks/votes_06_vslaykovsky-nesp-thermonet/nesp-thermonet.ipynb)
- [votes_08_awater1223-fork-deletion-specific-ensemble-python](notebooks/votes_08_awater1223-fork-deletion-specific-ensemble-python/fork-deletion-specific-ensemble-python.ipynb)
- [votes_10_shlomoron-nesp-relaxed-rosetta-scores](notebooks/votes_10_shlomoron-nesp-relaxed-rosetta-scores/nesp-relaxed-rosetta-scores.ipynb)

Top-voted notebooks cover extensive EDA and feature engineering from AlphaFold2 PDB files, external mutation datasets, and computational biology tools like DeepDDG, Rosetta, and ThermoNet. They establish strong tabular baselines using XGBoost and demonstrate how rank-normalizing heterogeneous structural/evolutionary features creates a robust foundation. Advanced approaches leverage custom 3D CNNs (ThermoNet) with differential voxel features and multi-task learning, while top submissions heavily rely on mutation-type-aware rank-based ensembling to merge physics-based and ML-derived signals.
