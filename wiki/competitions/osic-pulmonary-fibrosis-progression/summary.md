# OSIC Pulmonary Fibrosis Progression (2020)

**Modality:** image · **Task:** forecasting · **Metric:** other · **Domain:** medical_imaging · **Prize:** $55,000 · **Teams:** 2,097

This competition required forecasting FVC and Confidence scores using limited clinical data combined with chest X-rays and 3D CT scans. Winning solutions prioritized robust cross-validation and heavily relied on blending or ensembling diverse models, such as neural networks and tree-based regressors. The most critical technical insight was developing hybrid architectures that effectively combine vision model outputs from processed CT scans with specialized tabular quantile regression, often requiring custom composite loss functions.

---

**Tags:** [image](../../by_modality/image.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [medical_imaging](../../by_domain/medical_imaging.md) · [2020](../../by_year/2020.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [cnn](../../by_model_family/cnn.md) · [mlp](../../by_model_family/mlp.md) · [transformer](../../by_model_family/transformer.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [cv-libs](../../by_framework_family/cv-libs.md) · [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_10](solutions/rank_10/solution.md)

This competition focused on predicting FVC and Confidence scores from limited clinical tabular data and chest imaging (X-rays and 3D CT scans). Winning approaches universally prioritized robust cross-validation over public leaderboard chasing, heavily relied on blending or ensembling diverse models (neural networks, tree-based regressors, and linear models), and emphasized careful preprocessing and feature derivation to handle small sample sizes and varying imaging modalities.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_allunia-pulmonary-dicom-preprocessing](notebooks/votes_01_allunia-pulmonary-dicom-preprocessing/pulmonary-dicom-preprocessing.ipynb)
- [votes_02_piantic-osic-pulmonary-fibrosis-progression-basic-eda](notebooks/votes_02_piantic-osic-pulmonary-fibrosis-progression-basic-eda/osic-pulmonary-fibrosis-progression-basic-eda.ipynb)
- [votes_03_ulrich07-osic-multiple-quantile-regression-starter](notebooks/votes_03_ulrich07-osic-multiple-quantile-regression-starter/osic-multiple-quantile-regression-starter.ipynb)
- [votes_04_andradaolteanu-pulmonary-fibrosis-competition-eda-dicom-prep](notebooks/votes_04_andradaolteanu-pulmonary-fibrosis-competition-eda-dicom-prep/pulmonary-fibrosis-competition-eda-dicom-prep.ipynb)
- [votes_05_khoongweihao-efficientnets-quantile-regression-inference](notebooks/votes_05_khoongweihao-efficientnets-quantile-regression-inference/efficientnets-quantile-regression-inference.ipynb)
- [votes_06_vbmokin-higher-lb-score-by-tuning-mloss-upgrade-visual](notebooks/votes_06_vbmokin-higher-lb-score-by-tuning-mloss-upgrade-visual/higher-lb-score-by-tuning-mloss-upgrade-visual.ipynb)
- [votes_07_leoisleo1-efficientnets-quantile-regression-inference](notebooks/votes_07_leoisleo1-efficientnets-quantile-regression-inference/efficientnets-quantile-regression-inference.ipynb)
- [votes_08_nxrprime-fibrosis-eda-fast-ai](notebooks/votes_08_nxrprime-fibrosis-eda-fast-ai/fibrosis-eda-fast-ai.ipynb)
- [votes_09_carlossouza-end-to-end-model-ct-scans-tabular](notebooks/votes_09_carlossouza-end-to-end-model-ct-scans-tabular/end-to-end-model-ct-scans-tabular.ipynb)
- [votes_10_christiandenich-quantile-reg-lr-schedulers-checkpoints](notebooks/votes_10_christiandenich-quantile-reg-lr-schedulers-checkpoints/quantile-reg-lr-schedulers-checkpoints.ipynb)

The community's top-voted notebooks primarily focus on exploratory data analysis and robust preprocessing of raw DICOM CT scans, emphasizing Hounsfield Unit normalization, lung segmentation, and metadata extraction. A significant portion of the work is dedicated to training hybrid architectures that combine EfficientNet-based vision models with tabular quantile regression, utilizing custom composite losses to align training objectives with the competition metric. Finally, inference pipelines demonstrate effective multi-modal blending strategies, careful cross-validation to prevent patient-level leakage, and aggressive caching to mitigate I/O bottlenecks.
