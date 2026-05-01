# PetFinder.my Adoption Prediction (2018)

**Modality:** multimodal · **Task:** classification · **Metric:** other · **Domain:** animal_adoption · **Prize:** $25,000 · **Teams:** 2,023

The PetFinder.my Adoption Prediction competition required predicting pet adoption outcomes using a multimodal mix of tabular, text, and image data. Winning solutions combined extensive modality-specific feature engineering with diverse ensembles of tree-based models and neural networks. The most critical technical insight involves rigorous cross-validation strategies, such as GroupKFold, and advanced post-processing techniques like adversarial validation to prevent data leakage and ensure distribution alignment.

---

**Tags:** [multimodal](../../by_modality/multimodal.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [animal_adoption](../../by_domain/animal_adoption.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [rnn](../../by_model_family/rnn.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_07](solutions/rank_07/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_13](solutions/rank_13/solution.md)

The PetFinder.my Adoption Prediction competition required participants to predict pet adoption outcomes using heterogeneous data modalities, including tabular metadata, text descriptions, and images. Winning approaches consistently leveraged extensive modality-specific feature engineering, robust cross-validation strategies (particularly GroupKFold on RescuerID to prevent leakage), and diverse ensembles of tree-based models, factorization machines, and neural networks. Success heavily depended on careful post-processing, adversarial validation for distribution alignment, and innovative techniques like quantile binning and unsupervised auto-encoder feature extraction.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_artgor-exploration-of-data-step-by-step](notebooks/votes_01_artgor-exploration-of-data-step-by-step/exploration-of-data-step-by-step.ipynb)
- [votes_02_ranjoranjan-single-xgboost-model](notebooks/votes_02_ranjoranjan-single-xgboost-model/single-xgboost-model.ipynb)
- [votes_03_wrosinski-baselinemodeling](notebooks/votes_03_wrosinski-baselinemodeling/baselinemodeling.ipynb)
- [votes_04_bminixhofer-how-bestpetting-cheated](notebooks/votes_04_bminixhofer-how-bestpetting-cheated/how-bestpetting-cheated.ipynb)
- [votes_05_aroraaman-quadratic-kappa-metric-explained-in-5-simple-steps](notebooks/votes_05_aroraaman-quadratic-kappa-metric-explained-in-5-simple-steps/quadratic-kappa-metric-explained-in-5-simple-steps.ipynb)
- [votes_06_christofhenkel-extract-image-features-from-pretrained-nn](notebooks/votes_06_christofhenkel-extract-image-features-from-pretrained-nn/extract-image-features-from-pretrained-nn.ipynb)
- [votes_07_skooch-petfinder-simple-lgbm-baseline](notebooks/votes_07_skooch-petfinder-simple-lgbm-baseline/petfinder-simple-lgbm-baseline.ipynb)
- [votes_08_reppy4620-xgboost](notebooks/votes_08_reppy4620-xgboost/xgboost.ipynb)
- [votes_09_jakubwasikowski-stratified-group-k-fold-cross-validation](notebooks/votes_09_jakubwasikowski-stratified-group-k-fold-cross-validation/stratified-group-k-fold-cross-validation.ipynb)

The community's top-voted notebooks primarily focus on establishing robust multimodal baselines by fusing tabular data, pretrained CNN image embeddings, and external JSON metadata into unified feature sets. They emphasize systematic EDA, rigorous cross-validation strategies, and metric-aware post-processing techniques like threshold optimization for ordinal regression. Additionally, the collection highlights critical competition integrity concerns, such as data leakage via external files, and provides foundational tutorials on evaluation metrics and grouping strategies.
