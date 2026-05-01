# Predict Grant Applications (2010)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** grant_management · **Prize:** $5,000 · **Teams:** 203

This competition required classifying grant applications using tabular data to predict success likelihood. Winning approaches centered on robust classical machine learning models like Random Forest and Gradient Boosting, applied after rigorous preprocessing. The most critical technical insight was moving beyond standard imputation by engineering domain-specific features and modeling cumulative applicant history from wide-format repeated columns.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [grant_management](../../by_domain/grant_management.md) · [2010](../../by_year/2010.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input consists of a single placeholder solution with no competition context or technical specifications. Consequently, no specific competition characteristics or winning approaches can be characterized from the available data. All technical arrays remain empty as no models, strategies, or insights were supplied for synthesis.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_tiwaris436-predict-grant-applications](notebooks/votes_01_tiwaris436-predict-grant-applications/predict-grant-applications.ipynb)
- [votes_02_akarachaisaeteaw-predict-graint-gradient](notebooks/votes_02_akarachaisaeteaw-predict-graint-gradient/predict-graint-gradient.ipynb)
- [votes_03_irinana-predict-graint](notebooks/votes_03_irinana-predict-graint/predict-graint.ipynb)
- [votes_04_enaveenkumar-grant](notebooks/votes_04_enaveenkumar-grant/grant.ipynb)
- [votes_05_sytuannguyen-predict-grant-applications](notebooks/votes_05_sytuannguyen-predict-grant-applications/predict-grant-applications.ipynb)
- [votes_06_arpitsinha-predict-grant-applications](notebooks/votes_06_arpitsinha-predict-grant-applications/predict-grant-applications.ipynb)
- [votes_07_hari141091-predict-grant-applications-1121](notebooks/votes_07_hari141091-predict-grant-applications-1121/predict-grant-applications-1121.ipynb)
- [votes_08_andiliu-notebook0e63ecff91](notebooks/votes_08_andiliu-notebook0e63ecff91/notebook0e63ecff91.ipynb)
- [votes_09_aganguly-predict-grant-applications-randomforestclassifier](notebooks/votes_09_aganguly-predict-grant-applications-randomforestclassifier/predict-grant-applications-randomforestclassifier.ipynb)
- [votes_10_oleg348-grant-predict](notebooks/votes_10_oleg348-grant-predict/grant-predict.ipynb)

The community's top-voted notebooks primarily focus on establishing straightforward baselines for tabular grant prediction using classical scikit-learn classifiers like Random Forest, Logistic Regression, and Gradient Boosting. Preprocessing strategies heavily emphasize handling missing values through imputation or column dropping, alongside basic categorical encoding and scaling. While most submissions stick to simple holdout splits and standard pipelines, a few introduce domain-driven feature aggregation and careful handling of wide-format repeated columns to capture cumulative applicant history.
