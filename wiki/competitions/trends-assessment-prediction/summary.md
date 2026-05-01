# TReNDS Neuroimaging (2020)

**Modality:** image · **Task:** regression · **Metric:** other · **Domain:** neuroimaging · **Prize:** $25,000 · **Teams:** 1,047

This competition required predicting neuroimaging targets using high-dimensional fMRI and tabular brain scan data, complicated by site bias and feature dimensionality. Winning solutions moved beyond pure deep learning, favoring highly diverse multi-level stacking ensembles that combined linear, tree-based, and kernel methods after aggressive dimensionality reduction. The most critical technical insight was the necessity of engineering robust connectivity features and applying site-specific normalization to stabilize predictions across varying data distributions.

---

**Tags:** [image](../../by_modality/image.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [neuroimaging](../../by_domain/neuroimaging.md) · [2020](../../by_year/2020.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_47](solutions/rank_47/solution.md)
- [rank_xx_147797](solutions/rank_xx_147797/solution.md)
- [rank_xx_162851](solutions/rank_xx_162851/solution.md)

This competition focused on predicting neuroimaging targets from high-dimensional 3D fMRI and tabular brain scan data, where domain shifts, site bias, and extreme feature dimensionality were major challenges. Winning approaches largely abandoned pure deep learning in favor of aggressive dimensionality reduction, train-test distribution alignment, and highly diverse multi-level stacking ensembles that blended linear models, tree-based regressors, and kernel methods. Success hinged on engineering robust connectivity/parcellation features, applying site-specific normalization, and carefully calibrating ensemble weights to bridge the CV-LB gap.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_aerdem4-rapids-svm-on-trends-neuroimaging](notebooks/votes_01_aerdem4-rapids-svm-on-trends-neuroimaging/rapids-svm-on-trends-neuroimaging.ipynb)
- [votes_02_rohitsingh9990-trends-eda-visualization-simple-baseline](notebooks/votes_02_rohitsingh9990-trends-eda-visualization-simple-baseline/trends-eda-visualization-simple-baseline.ipynb)
- [votes_03_tunguz-rapids-ensemble-for-trends-neuroimaging](notebooks/votes_03_tunguz-rapids-ensemble-for-trends-neuroimaging/rapids-ensemble-for-trends-neuroimaging.ipynb)
- [votes_04_saife245-neuroimaging-in-depth-understanding-eda-model](notebooks/votes_04_saife245-neuroimaging-in-depth-understanding-eda-model/neuroimaging-in-depth-understanding-eda-model.ipynb)
- [votes_05_rftexas-trends-eda-lightgbm-rapids-ai-svm](notebooks/votes_05_rftexas-trends-eda-lightgbm-rapids-ai-svm/trends-eda-lightgbm-rapids-ai-svm.ipynb)
- [votes_06_gunesevitan-trends-neuroimaging-data-analysis-3d-features](notebooks/votes_06_gunesevitan-trends-neuroimaging-data-analysis-3d-features/trends-neuroimaging-data-analysis-3d-features.ipynb)
- [votes_07_andypenrose-baggingregressor-rapids-ensemble](notebooks/votes_07_andypenrose-baggingregressor-rapids-ensemble/baggingregressor-rapids-ensemble.ipynb)
- [votes_08_soham1024-visualization-using-nilearn](notebooks/votes_08_soham1024-visualization-using-nilearn/visualization-using-nilearn.ipynb)
- [votes_09_tanulsingh077-achieving-sota-results-with-tabnet](notebooks/votes_09_tanulsingh077-achieving-sota-results-with-tabnet/achieving-sota-results-with-tabnet.ipynb)
- [votes_10_tarunpaparaju-trends-neuroimaging-2d-slice-resnet-pytorch](notebooks/votes_10_tarunpaparaju-trends-neuroimaging-2d-slice-resnet-pytorch/trends-neuroimaging-2d-slice-resnet-pytorch.ipynb)

The community's top notebooks primarily focus on exploratory data analysis of multimodal neuroimaging features, GPU-accelerated tabular baselines, and deep learning architectures tailored for multi-target regression. Contributors emphasize critical preprocessing steps like scaling high-dimensional functional connectivity matrices, mitigating scanner site bias, and leveraging specialized libraries for 3D brain map visualization. Several approaches also explore efficient ensembling techniques and attention-based models to stabilize predictions across diverse clinical targets.
