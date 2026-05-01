# PLAsTiCC Astronomical Classification (2018)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** astronomy · **Prize:** $25,000 · **Teams:** 1,089

The PLAsTiCC competition required classifying astronomical supernova and transient light curves using tabular data, focusing on mitigating severe distribution shifts and handling rare classes. Winning solutions combined extensive domain-specific feature engineering with hybrid ensembles of gradient boosting and neural networks. The most critical technical insight was the necessity of custom post-processing and pseudo-labeling techniques to bridge the gap between cross-validation performance and the final leaderboard score.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [astronomy](../../by_domain/astronomy.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_14](solutions/rank_14/solution.md)
- [rank_20](solutions/rank_20/solution.md)
- [rank_xx_75050](solutions/rank_xx_75050/solution.md)

This competition focused on classifying astronomical supernova and transient light curves, heavily emphasizing the mitigation of severe train/test distribution shifts and the handling of rare, ambiguous classes. Winning approaches universally relied on extensive, domain-specific feature engineering combined with hybrid ensembles of gradient boosting trees and neural networks, often leveraging pseudo-labeling, targeted data degradation, and custom post-processing formulas to bridge the cross-validation to leaderboard gap.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_meaninglesslives-simple-neural-net-for-time-series-classification](notebooks/votes_01_meaninglesslives-simple-neural-net-for-time-series-classification/simple-neural-net-for-time-series-classification.ipynb)
- [votes_02_michaelapers-the-plasticc-astronomy-starter-kit](notebooks/votes_02_michaelapers-the-plasticc-astronomy-starter-kit/the-plasticc-astronomy-starter-kit.ipynb)
- [votes_05_michaelapers-the-plasticc-astronomy-classification-demo](notebooks/votes_05_michaelapers-the-plasticc-astronomy-classification-demo/the-plasticc-astronomy-classification-demo.ipynb)
- [votes_06_kyleboone-naive-benchmark-galactic-vs-extragalactic](notebooks/votes_06_kyleboone-naive-benchmark-galactic-vs-extragalactic/naive-benchmark-galactic-vs-extragalactic.ipynb)
- [votes_07_iprapas-ideas-from-kernels-and-discussion-lb-1-135](notebooks/votes_07_iprapas-ideas-from-kernels-and-discussion-lb-1-135/ideas-from-kernels-and-discussion-lb-1-135.ipynb)
- [votes_08_jimpsull-collaboratingwithkagglecommunity-1-037-lb](notebooks/votes_08_jimpsull-collaboratingwithkagglecommunity-1-037-lb/collaboratingwithkagglecommunity-1-037-lb.ipynb)
- [votes_09_mithrillion-all-classes-light-curve-characteristics-updated](notebooks/votes_09_mithrillion-all-classes-light-curve-characteristics-updated/all-classes-light-curve-characteristics-updated.ipynb)

The community's top-voted notebooks for the PLAsTiCC competition focus on transforming irregular astronomical light curves into tabular features, establishing robust baselines with MLPs and LightGBM, and rigorously addressing severe class imbalance through custom weighted loss functions and SMOTE. They emphasize memory-efficient chunked inference, domain-specific feature extraction (e.g., tsfresh, cesium, Lomb-Scargle), and heuristic probability calibration for unseen classes.
