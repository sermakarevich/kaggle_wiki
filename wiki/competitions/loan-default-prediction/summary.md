# Loan Default Prediction - Imperial College London (2014)

**Modality:** tabular · **Task:** regression · **Metric:** mae · **Domain:** credit_risk · **Prize:** $10,000 · **Teams:** 672

This competition required predicting loan default risk using tabular credit data, evaluated via Mean Absolute Error. Winning approaches centered on systematic data preprocessing, utilizing techniques like Weight of Evidence encoding and dimensionality reduction, followed by robust ensemble models such as XGBoost and H2O AutoML. The most important technical insight was the necessity of rigorous cross-validation pipelines to ensure model stability and generalization across diverse data splits.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [mae](../../by_metric/mae.md) · [credit_risk](../../by_domain/credit_risk.md) · [2014](../../by_year/2014.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided input contains no substantive data, solution details, or writeup content to analyze. As a result, no competition characteristics or winning approaches can be characterized, and all requested arrays remain empty.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_panamby-loan-default-prediction](notebooks/votes_01_panamby-loan-default-prediction/loan-default-prediction.ipynb)
- [votes_02_kittiyaneerungon-loan-default-prediction](notebooks/votes_02_kittiyaneerungon-loan-default-prediction/loan-default-prediction.ipynb)
- [votes_03_ma12492002-ml-loan-default-prediction](notebooks/votes_03_ma12492002-ml-loan-default-prediction/ml-loan-default-prediction.ipynb)
- [votes_04_kinsiangchia-loan-default-prediction-rf-xg-svr](notebooks/votes_04_kinsiangchia-loan-default-prediction-rf-xg-svr/loan-default-prediction-rf-xg-svr.ipynb)
- [votes_05_darisdzakwanhoesien2-loan-default-prediction-imperial-college-london](notebooks/votes_05_darisdzakwanhoesien2-loan-default-prediction-imperial-college-london/loan-default-prediction-imperial-college-london.ipynb)
- [votes_06_solmazha-random-forest](notebooks/votes_06_solmazha-random-forest/random-forest.ipynb)
- [votes_07_rajvidoshi-loan-default-prediction-with-pca](notebooks/votes_07_rajvidoshi-loan-default-prediction-with-pca/loan-default-prediction-with-pca.ipynb)
- [votes_08_praveengovi-loan-default-prediction-modeling-automlh2o](notebooks/votes_08_praveengovi-loan-default-prediction-modeling-automlh2o/loan-default-prediction-modeling-automlh2o.ipynb)
- [votes_09_samudra89-01-credit-risk-modeling](notebooks/votes_09_samudra89-01-credit-risk-modeling/01-credit-risk-modeling.ipynb)
- [votes_10_chrismw-loan-default-scorecard-model-development](notebooks/votes_10_chrismw-loan-default-scorecard-model-development/loan-default-scorecard-model-development.ipynb)

The top-voted notebooks primarily establish reproducible baseline pipelines for loan default prediction, focusing on systematic data cleaning, missing value imputation, and feature scaling. They explore diverse preprocessing and feature engineering techniques, including correlation filtering, PCA dimensionality reduction, Weight of Evidence encoding, and SMOTE for class imbalance. Model selection spans traditional classifiers (Random Forest, Logistic Regression, XGBoost) to advanced approaches like SVR, binomial GLMs, and H2O AutoML ensembles, with evaluations relying heavily on cross-validation and holdout splits.
