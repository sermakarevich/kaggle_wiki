# ICR - Identifying Age-Related Conditions (2023)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** medical_health · **Prize:** $60,000 · **Teams:** 6,430

This tabular medical classification competition required identifying age-related conditions using complex, potentially temporal data. Winning approaches combined highly regularized Deep Neural Networks or traditional gradient boosting models with careful feature filtering. The most critical technical insight was the necessity of robust validation strategies, such as time-based splitting and aggressive regularization, to mitigate severe training instability and distribution shifts.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [medical_health](../../by_domain/medical_health.md) · [2023](../../by_year/2023.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_02](solutions/rank_02/solution.md)
- [rank_xx_409596](solutions/rank_xx_409596/solution.md)
- [rank_xx_430843](solutions/rank_xx_430843/solution.md)

This tabular competition, likely involving medical or temporal data, was won through divergent but highly disciplined approaches that prioritized robust validation and regularization over complex feature engineering. Top solutions either leveraged carefully regularized Deep Neural Networks with custom projections and high dropout, or combined traditional tree-based models with temporal-aware cross-validation and manual feature filtering. Across all winning pipelines, success hinged on mitigating severe training instability and distribution shifts through repeated CV, time-based splitting, and conservative post-processing.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gusthema-identifying-age-related-conditions-w-tfdf](notebooks/votes_01_gusthema-identifying-age-related-conditions-w-tfdf/identifying-age-related-conditions-w-tfdf.ipynb)
- [votes_02_vadimkamaev-postprocessin-ensemble](notebooks/votes_02_vadimkamaev-postprocessin-ensemble/postprocessin-ensemble.ipynb)
- [votes_03_aikhmelnytskyy-public-krni-pdi-with-two-additional-models](notebooks/votes_03_aikhmelnytskyy-public-krni-pdi-with-two-additional-models/public-krni-pdi-with-two-additional-models.ipynb)
- [votes_04_vadimkamaev-icr-identify-age](notebooks/votes_04_vadimkamaev-icr-identify-age/icr-identify-age.ipynb)
- [votes_05_raddar-icr-competition-analysis-and-findings](notebooks/votes_05_raddar-icr-competition-analysis-and-findings/icr-competition-analysis-and-findings.ipynb)
- [votes_06_datafan07-icr-simple-eda-baseline](notebooks/votes_06_datafan07-icr-simple-eda-baseline/icr-simple-eda-baseline.ipynb)
- [votes_07_vaibhavjain2004-public-krni-pdi](notebooks/votes_07_vaibhavjain2004-public-krni-pdi/public-krni-pdi.ipynb)
- [votes_08_tetsutani-icr-iarc-eda-ensemble-and-stacking-baseline](notebooks/votes_08_tetsutani-icr-iarc-eda-ensemble-and-stacking-baseline/icr-iarc-eda-ensemble-and-stacking-baseline.ipynb)
- [votes_09_vadimkamaev-tabpfn-postprocessing](notebooks/votes_09_vadimkamaev-tabpfn-postprocessing/tabpfn-postprocessing.ipynb)
- [votes_10_maverickss26-lb-0-06-icr](notebooks/votes_10_maverickss26-lb-0-06-icr/lb-0-06-icr.ipynb)

The community's top-voted notebooks for the ICR competition primarily focus on tabular classification pipelines that aggressively address severe class imbalance through resampling, custom loss functions, and post-inference probability calibration. A dominant trend involves blending traditional gradient boosting models (XGBoost, CatBoost, LightGBM) with modern tabular foundation models like TabPFN, often optimized via Optuna or stacked into secondary learners. Additionally, several analyses highlight critical data artifacts, such as temporal drift and missingness patterns, emphasizing the need for robust validation strategies and feature engineering beyond standard baselines.
