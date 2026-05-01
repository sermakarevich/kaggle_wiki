# ISIC 2024 - Skin Cancer Detection with 3D-TBP (2024)

**Modality:** image · **Task:** classification · **Metric:** other · **Domain:** medical_imaging · **Prize:** $80,000 · **Teams:** 2,739

The ISIC 2024 competition required classifying melanoma using a combination of dermatoscopic images and patient metadata. Winning solutions utilized hybrid pipelines that integrated diverse vision backbones with gradient boosting models, treating image features as structured inputs. The most critical technical insight was the necessity of rigorous patient-level cross-validation and feature engineering to prevent data leakage and effectively manage severe class imbalance.

---

**Tags:** [image](../../by_modality/image.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2024](../../by_year/2024.md)
**Models:** [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_12](solutions/rank_12/solution.md)
- [rank_24](solutions/rank_24/solution.md)

The ISIC 2024 competition focused on melanoma detection and classification, requiring robust integration of medical imaging and tabular patient metadata. Winning approaches predominantly leveraged hybrid pipelines that combined diverse vision backbones (e.g., EVA02, SwinV2, ConvNeXtV2) with gradient boosting ensembles (CatBoost, LightGBM, XGBoost), emphasizing rigorous patient-level cross-validation, strategic feature engineering, and careful ensemble weighting to mitigate overfitting and distribution shifts.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_motono0223-isic-pytorch-training-baseline-image-only](notebooks/votes_01_motono0223-isic-pytorch-training-baseline-image-only/isic-pytorch-training-baseline-image-only.ipynb)
- [votes_02_murashow-tabular-with-image-features-lightgbm](notebooks/votes_02_murashow-tabular-with-image-features-lightgbm/tabular-with-image-features-lightgbm.ipynb)
- [votes_03_greysky-isic-2024-only-tabular-data](notebooks/votes_03_greysky-isic-2024-only-tabular-data/isic-2024-only-tabular-data.ipynb)
- [votes_04_dschettler8845-isic-detect-skin-cancer-let-s-learn-together](notebooks/votes_04_dschettler8845-isic-detect-skin-cancer-let-s-learn-together/isic-detect-skin-cancer-let-s-learn-together.ipynb)
- [votes_05_motono0223-isic-tabular-model-image-model-features](notebooks/votes_05_motono0223-isic-tabular-model-image-model-features/isic-tabular-model-image-model-features.ipynb)
- [votes_06_snnclsr-tabular-ensemble-lgbm-catboost](notebooks/votes_06_snnclsr-tabular-ensemble-lgbm-catboost/tabular-ensemble-lgbm-catboost.ipynb)
- [votes_07_motono0223-isic-pytorch-inference-baseline-image-only](notebooks/votes_07_motono0223-isic-pytorch-inference-baseline-image-only/isic-pytorch-inference-baseline-image-only.ipynb)
- [votes_08_inversion-isic-2024-efficiency-lb](notebooks/votes_08_inversion-isic-2024-efficiency-lb/isic-2024-efficiency-lb.ipynb)
- [votes_09_richolson-isic-2024-borrowed-179lb-tabular-oof-imagenet](notebooks/votes_09_richolson-isic-2024-borrowed-179lb-tabular-oof-imagenet/isic-2024-borrowed-179lb-tabular-oof-imagenet.ipynb)
- [votes_10_richolson-isic-2024-magic-noise-for-lb-overfit](notebooks/votes_10_richolson-isic-2024-magic-noise-for-lb-overfit/isic-2024-magic-noise-for-lb-overfit.ipynb)

The top-voted notebooks for ISIC 2024 primarily establish robust baselines across image-only, tabular-only, and hybrid modalities, emphasizing heavy hand-crafted feature engineering and patient-level normalization to handle clinical metadata. They consistently address severe class imbalance through targeted sampling techniques and employ stratified group cross-validation to prevent patient-level data leakage. Advanced approaches focus on integrating pre-trained vision model outputs as tabular features and optimizing gradient boosting ensembles for partial AUC metrics aligned with clinical triaging requirements.
