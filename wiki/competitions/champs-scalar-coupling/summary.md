# Predicting Molecular Properties (2019)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** computational_chemistry · **Prize:** $30,000 · **Teams:** 2,737

The competition required predicting molecular spin-coupling constants using 3D atomic coordinates and bond metadata. Winning solutions moved away from traditional GNNs and manual features, favoring end-to-end transformer architectures and custom soft graph transformers processing raw molecular point clouds. Success critically depended on sophisticated ensembling and correctly implementing rotational/positional invariance to optimize for the MAE metric.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [computational_chemistry](../../by_domain/computational_chemistry.md) · [2019](../../by_year/2019.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_10](solutions/rank_10/solution.md)

The CHAMPS Scalar Coupling competition focused on predicting molecular spin-coupling constants from 3D atomic coordinates and bond metadata. Winning approaches largely abandoned traditional graph neural networks and manual feature engineering in favor of end-to-end transformer architectures, custom soft graph transformers, and hybrid GNN-transformer models that process raw molecular point clouds or meta-graphs. Success hinged on sophisticated ensembling strategies, careful handling of rotational/positional invariance, and aligning prediction blending with the MAE metric.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_artgor-molecular-properties-eda-and-models](notebooks/votes_01_artgor-molecular-properties-eda-and-models/molecular-properties-eda-and-models.ipynb)
- [votes_02_artgor-brute-force-feature-engineering](notebooks/votes_02_artgor-brute-force-feature-engineering/brute-force-feature-engineering.ipynb)
- [votes_03_todnewman-keras-neural-net-for-champs](notebooks/votes_03_todnewman-keras-neural-net-for-champs/keras-neural-net-for-champs.ipynb)
- [votes_04_artgor-using-meta-features-to-improve-model](notebooks/votes_04_artgor-using-meta-features-to-improve-model/using-meta-features-to-improve-model.ipynb)
- [votes_05_criskiev-distance-is-all-you-need-lb-1-481](notebooks/votes_05_criskiev-distance-is-all-you-need-lb-1-481/distance-is-all-you-need-lb-1-481.ipynb)
- [votes_06_adrianoavelar-eachtype](notebooks/votes_06_adrianoavelar-eachtype/eachtype.ipynb)
- [votes_08_fnands-1-mpnn](notebooks/votes_08_fnands-1-mpnn/1-mpnn.ipynb)
- [votes_09_borisdee-how-to-easy-visualization-of-molecules](notebooks/votes_09_borisdee-how-to-easy-visualization-of-molecules/how-to-easy-visualization-of-molecules.ipynb)
- [votes_10_kabure-simple-eda-lightgbm-autotuning-w-hyperopt](notebooks/votes_10_kabure-simple-eda-lightgbm-autotuning-w-hyperopt/simple-eda-lightgbm-autotuning-w-hyperopt.ipynb)

The community's top notebooks primarily focus on exploratory data analysis, baseline modeling, and extensive feature engineering for molecular scalar coupling prediction. They heavily leverage tree-based models like LightGBM alongside custom deep learning architectures (multi-output dense networks and Message Passing Neural Networks), emphasizing distance-based geometric features, group aggregations, and auxiliary meta-features. Cross-validation strategies range from grouped K-Fold to holdout splits, with ensembling approaches varying from simple fold averaging to single-model baselines.
