# Mechanisms of Action (MoA) Prediction (2020)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** drug_discovery · **Prize:** $30,000 · **Teams:** 4,373

This competition required predicting drug mechanisms of action using high-dimensional tabular genomic and cellular data, necessitating robust handling of class imbalance and small sample sizes. Winning solutions utilized diverse model ensembles combined with advanced feature engineering, such as dimensionality reduction and specialized normalization techniques. The most critical technical insight was the necessity of rigorous cross-validation strategies and prediction averaging to stabilize performance and prevent overfitting to the training distribution.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [drug_discovery](../../by_domain/drug_discovery.md) · [2020](../../by_year/2020.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_560](solutions/rank_560/solution.md)

This competition focused on predicting drug response from high-dimensional tabular genomic and cellular data, requiring robust handling of small sample sizes, class imbalance, and seen versus unseen drug distributions. Winning approaches consistently leveraged diverse model ensembles, advanced feature engineering (including dimensionality reduction and 2D image mapping), and carefully designed cross-validation strategies to prevent overfitting and align with the test distribution.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_isaienkov-mechanisms-of-action-moa-prediction-eda](notebooks/votes_02_isaienkov-mechanisms-of-action-moa-prediction-eda/mechanisms-of-action-moa-prediction-eda.ipynb)
- [votes_03_namanj27-new-baseline-pytorch-moa](notebooks/votes_03_namanj27-new-baseline-pytorch-moa/new-baseline-pytorch-moa.ipynb)
- [votes_04_vbmokin-moa-pytorch-rankgauss-pca-nn-upgrade-3d-visual](notebooks/votes_04_vbmokin-moa-pytorch-rankgauss-pca-nn-upgrade-3d-visual/moa-pytorch-rankgauss-pca-nn-upgrade-3d-visual.ipynb)
- [votes_05_fchmiel-xgboost-baseline-multilabel-classification](notebooks/votes_05_fchmiel-xgboost-baseline-multilabel-classification/xgboost-baseline-multilabel-classification.ipynb)
- [votes_06_yasufuminakama-moa-pytorch-nn-starter](notebooks/votes_06_yasufuminakama-moa-pytorch-nn-starter/moa-pytorch-nn-starter.ipynb)
- [votes_07_vikazrajpurohit-3-model-training-and-inference](notebooks/votes_07_vikazrajpurohit-3-model-training-and-inference/3-model-training-and-inference.ipynb)
- [votes_08_riadalmadani-pytorch-cv-0-0145-lb-0-01839](notebooks/votes_08_riadalmadani-pytorch-cv-0-0145-lb-0-01839/pytorch-cv-0-0145-lb-0-01839.ipynb)
- [votes_09_simakov-keras-multilabel-neural-network-v1-2](notebooks/votes_09_simakov-keras-multilabel-neural-network-v1-2/keras-multilabel-neural-network-v1-2.ipynb)
- [votes_10_underwearfitting-make-final-submission-the-efficient-way](notebooks/votes_10_underwearfitting-make-final-submission-the-efficient-way/make-final-submission-the-efficient-way.ipynb)

The community's top-voted notebooks for the MoA/LISH-MOA competition primarily establish reproducible multilabel tabular baselines, implement iterative training pipelines, and orchestrate final ensembles. They heavily emphasize handling extreme class imbalance, spiky biological expression distributions, and control-group contamination through techniques like PCA, RankGauss normalization, variance thresholding, and multilabel stratified cross-validation. Final submissions consistently rely on averaging predictions across multiple CV folds and random seeds, with some authors applying weighted ensembles or two-stage pretrain-and-finetune strategies to stabilize performance.
