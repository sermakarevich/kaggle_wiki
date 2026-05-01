# IEEE-CIS Fraud Detection (2019)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** fraud_detection · **Prize:** $20,000 · **Teams:** 6,351

The competition required predicting client-level fraud risk rather than individual transaction fraud, demanding robust generalization to unseen clients. Winning solutions utilized stacked or blended gradient boosting models, focusing on time-aware cross-validation and aggressive feature aggregation. The most critical insight is shifting the prediction target to the client level and employing temporal cross-validation to mitigate severe distribution shifts and overfitting.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [fraud_detection](../../by_domain/fraud_detection.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_09](solutions/rank_09/solution.md)
- [rank_21](solutions/rank_21/solution.md)
- [rank_xx_111257](solutions/rank_xx_111257/solution.md)

The IEEE-CIS Fraud Detection competition centers on predicting fraudulent clients rather than individual transactions, with the primary challenge being generalization to unseen clients and handling severe distribution shifts over time. Winning approaches consistently shifted the prediction target to the client level, leveraging temporal cross-validation, aggressive feature aggregation, and client-level post-processing to mitigate overfitting. The top solutions converged on stacking or blending multiple gradient boosting models while carefully engineering sequence-based and time-consistent features to capture long-term fraud patterns.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_artgor-eda-and-models](notebooks/votes_01_artgor-eda-and-models/eda-and-models.ipynb)
- [votes_02_kabure-extensive-eda-and-modeling-xgb-hyperopt](notebooks/votes_02_kabure-extensive-eda-and-modeling-xgb-hyperopt/extensive-eda-and-modeling-xgb-hyperopt.ipynb)
- [votes_03_cdeotte-xgb-fraud-with-magic-0-9600](notebooks/votes_03_cdeotte-xgb-fraud-with-magic-0-9600/xgb-fraud-with-magic-0-9600.ipynb)
- [votes_04_shahules-tackling-class-imbalance](notebooks/votes_04_shahules-tackling-class-imbalance/tackling-class-imbalance.ipynb)
- [votes_05_jesucristo-fraud-complete-eda](notebooks/votes_05_jesucristo-fraud-complete-eda/fraud-complete-eda.ipynb)
- [votes_06_paulorzp-gmean-of-low-correlation-lb-0-952x](notebooks/votes_06_paulorzp-gmean-of-low-correlation-lb-0-952x/gmean-of-low-correlation-lb-0-952x.ipynb)
- [votes_07_robikscube-ieee-fraud-detection-first-look-and-eda](notebooks/votes_07_robikscube-ieee-fraud-detection-first-look-and-eda/ieee-fraud-detection-first-look-and-eda.ipynb)
- [votes_08_davidcairuz-feature-engineering-lightgbm](notebooks/votes_08_davidcairuz-feature-engineering-lightgbm/feature-engineering-lightgbm.ipynb)
- [votes_09_nroman-lgb-single-model-lb-0-9419](notebooks/votes_09_nroman-lgb-single-model-lb-0-9419/lgb-single-model-lb-0-9419.ipynb)
- [votes_10_kyakovlev-ieee-gb-2-make-amount-useful-again](notebooks/votes_10_kyakovlev-ieee-gb-2-make-amount-useful-again/ieee-gb-2-make-amount-useful-again.ipynb)

The community's top-voted notebooks collectively establish a robust baseline workflow for the IEEE-CIS Fraud Detection competition, emphasizing rigorous exploratory data analysis, memory optimization, and time-aware validation to prevent leakage. Authors heavily rely on gradient boosting frameworks (LightGBM and XGBoost) combined with domain-driven feature engineering, such as temporal decomposition, group aggregations, and categorical encoding strategies. The collection also highlights critical handling of severe class imbalance, hyperparameter optimization, and post-processing techniques like UID-based prediction averaging and correlation-weighted ensembling.
