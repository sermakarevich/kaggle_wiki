# NeurIPS - Open Polymer Prediction 2025 (2025)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** materials_science · **Prize:** $50,000 · **Teams:** 2,240

The competition required predicting multiple polymer properties using a combination of SMILES strings and external tabular data. Winning solutions combined extensive molecular feature engineering with modern foundation models and automated tabular ensembles, prioritizing robust cross-validation and distribution alignment. The most critical technical insight is that preventing data leakage and systematically correcting for distribution shifts often yields greater performance gains than optimizing model complexity.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [materials_science](../../by_domain/materials_science.md) · [2025](../../by_year/2025.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [rnn](../../by_model_family/rnn.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [huggingface](../../by_framework_family/huggingface.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_20](solutions/rank_20/solution.md)

The Open Polymer Prediction 2025 competition focused on predicting multiple polymer properties from SMILES strings and external datasets, where winning approaches heavily emphasized rigorous data cleaning, strict train/test leakage prevention, and target-specific post-processing to correct systematic distribution shifts. Top solutions combined extensive molecular feature engineering with a mix of modern foundation models (BERT variants, Uni-Mol), automated tabular tuning (AutoGluon), and tree-based ensembles, ultimately favoring robust cross-validation schemes and distribution alignment over complex model architectures.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_alexliu99-neurips-2025-open-polymer-challenge-tutorial](notebooks/votes_01_alexliu99-neurips-2025-open-polymer-challenge-tutorial/neurips-2025-open-polymer-challenge-tutorial.ipynb)
- [votes_02_dmitryuarov-neurips-baseline-external-data](notebooks/votes_02_dmitryuarov-neurips-baseline-external-data/neurips-baseline-external-data.ipynb)
- [votes_03_richolson-smiles-rdkit-lgbm-ftw](notebooks/votes_03_richolson-smiles-rdkit-lgbm-ftw/smiles-rdkit-lgbm-ftw.ipynb)
- [votes_04_alejandrolopezrincon-extra-data-with-fs-starting-point](notebooks/votes_04_alejandrolopezrincon-extra-data-with-fs-starting-point/extra-data-with-fs-starting-point.ipynb)
- [votes_05_mtinti-neurips-preparedataset-predict](notebooks/votes_05_mtinti-neurips-preparedataset-predict/neurips-preparedataset-predict.ipynb)
- [votes_06_mtinti-neurips-autogluon-predict2](notebooks/votes_06_mtinti-neurips-autogluon-predict2/neurips-autogluon-predict2.ipynb)
- [votes_07_adamlogman-neurips-ensemble-xgb-extratrees](notebooks/votes_07_adamlogman-neurips-ensemble-xgb-extratrees/neurips-ensemble-xgb-extratrees.ipynb)
- [votes_08_digantabhattacharya-neurips25-opp-rdkit-xgb-baseline-model](notebooks/votes_08_digantabhattacharya-neurips25-opp-rdkit-xgb-baseline-model/neurips25-opp-rdkit-xgb-baseline-model.ipynb)
- [votes_09_yusuketogashi-lb-0-66-no-datasets-no-problem](notebooks/votes_09_yusuketogashi-lb-0-66-no-datasets-no-problem/lb-0-66-no-datasets-no-problem.ipynb)
- [votes_10_senkin13-baseline-rdkit-descriptors-features](notebooks/votes_10_senkin13-baseline-rdkit-descriptors-features/baseline-rdkit-descriptors-features.ipynb)

The community's top-voted notebooks primarily focus on establishing robust baselines for multi-target polymer property prediction using SMILES-derived molecular features. Authors consistently leverage cheminformatics libraries like RDKit and Mordred to extract physicochemical descriptors and graph topology metrics, feeding them into tabular gradient boosting models or automated ML frameworks. A recurring theme across solutions is the strategic augmentation of training data via external datasets, careful handling of missing values and distributional skew, and pragmatic approaches to leaderboard optimization, including explicit exploitation of test-set label leakage.
