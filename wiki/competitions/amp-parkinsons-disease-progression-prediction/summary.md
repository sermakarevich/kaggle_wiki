# AMP®-Parkinson's Disease Progression Prediction (2023)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** medical_biology · **Prize:** $60,000 · **Teams:** 1,805

This competition required predicting UPDRS scores for Parkinson's disease using sparse clinical and high-dimensional biological data. Winning solutions focused heavily on temporal feature engineering and robust visit-pattern modeling, often prioritizing these structured time features over complex omics data. The most critical technical insight is the necessity of rigorous validation alignment and careful handling of data leakage when modeling longitudinal medical progression.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [medical_biology](../../by_domain/medical_biology.md) · [2023](../../by_year/2023.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_08](solutions/rank_08/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_13](solutions/rank_13/solution.md)
- [rank_89](solutions/rank_89/solution.md)

This competition focused on predicting UPDRS scores for Parkinson's disease patients using sparse clinical visit data and high-dimensional biological measurements. Winning approaches universally prioritized careful temporal feature engineering, cohort stratification, and rigorous validation alignment over complex biological signal extraction, often discarding noisy protein/peptide data in favor of robust visit-pattern modeling.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_vitalykudelya-protein-npx-groups-trend](notebooks/votes_01_vitalykudelya-protein-npx-groups-trend/protein-npx-groups-trend.ipynb)
- [votes_02_gusthema-parkinson-s-disease-progression-prediction-w-tfdf](notebooks/votes_02_gusthema-parkinson-s-disease-progression-prediction-w-tfdf/parkinson-s-disease-progression-prediction-w-tfdf.ipynb)
- [votes_03_gunesevitan-amp-pdpp-baselines](notebooks/votes_03_gunesevitan-amp-pdpp-baselines/amp-pdpp-baselines.ipynb)
- [votes_04_craigmthomas-amp-eda-models](notebooks/votes_04_craigmthomas-amp-eda-models/amp-eda-models.ipynb)
- [votes_05_vitalykudelya-only-trends](notebooks/votes_05_vitalykudelya-only-trends/only-trends.ipynb)
- [votes_06_bibanh-update-57-4-train-inference-randomforest](notebooks/votes_06_bibanh-update-57-4-train-inference-randomforest/update-57-4-train-inference-randomforest.ipynb)
- [votes_07_vitalykudelya-explain-dataset-test-api-cross-validation-tips](notebooks/votes_07_vitalykudelya-explain-dataset-test-api-cross-validation-tips/explain-dataset-test-api-cross-validation-tips.ipynb)
- [votes_08_kimtaehun-simple-preprocessing-for-time-series-prediction](notebooks/votes_08_kimtaehun-simple-preprocessing-for-time-series-prediction/simple-preprocessing-for-time-series-prediction.ipynb)
- [votes_09_ambrosm-pdpp-almost-only-trends](notebooks/votes_09_ambrosm-pdpp-almost-only-trends/pdpp-almost-only-trends.ipynb)
- [votes_10_dearxsoso-using-feature-selection-xgboost-trend](notebooks/votes_10_dearxsoso-using-feature-selection-xgboost-trend/using-feature-selection-xgboost-trend.ipynb)

The community's top-voted notebooks primarily establish robust statistical and mathematical baselines using linear trends, visit-month medians, and quantile-based adjustments to predict Parkinson's disease progression. Alongside these baselines, they provide comprehensive EDA to address data leakage, handle sparse longitudinal omics data, and clarify the iterative test API mechanics. Finally, they leverage tree-based architectures like Random Forests, XGBoost, and TensorFlow Decision Forests as strong, interpretable tabular models, often fine-tuned with custom SMAPE metrics and temporal feature engineering.
