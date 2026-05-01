# Africa Soil Property Prediction Challenge  (2014)

**Modality:** tabular · **Task:** regression · **Metric:** rmse · **Domain:** soil_science · **Prize:** $8,000 · **Teams:** 1,231

The competition required predicting multiple soil properties using tabular data, framed as a multi-output regression task. Winning approaches leveraged diverse baseline models, such as LightGBM and MLPs, often implementing per-target modeling to handle independent outputs. The most critical technical insight is the necessity of robust feature engineering, specifically creating derivative features and managing multicollinearity to stabilize predictions across all targets.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmse](../../by_metric/rmse.md) · [soil_science](../../by_domain/soil_science.md) · [2014](../../by_year/2014.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

The provided solution analyses contained no specific details regarding the competition focus or the methodologies employed by the top participants. Consequently, the cross-solution summary reflects an absence of reported techniques, with all array fields remaining empty as no data was supplied.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_chachiawacef-africa-soil-property-prediction-0-6-mse](notebooks/votes_01_chachiawacef-africa-soil-property-prediction-0-6-mse/africa-soil-property-prediction-0-6-mse.ipynb)
- [votes_02_datubadiver-notebookd328f54f81](notebooks/votes_02_datubadiver-notebookd328f54f81/notebookd328f54f81.ipynb)
- [votes_03_ramazanulus-africa-soil-regression-with-deep-learning](notebooks/votes_03_ramazanulus-africa-soil-regression-with-deep-learning/africa-soil-regression-with-deep-learning.ipynb)
- [votes_04_nickoreese-africa-soil-regression](notebooks/votes_04_nickoreese-africa-soil-regression/africa-soil-regression.ipynb)
- [votes_05_sahshashi-stacking-regressor](notebooks/votes_05_sahshashi-stacking-regressor/stacking-regressor.ipynb)

The community's top notebooks focus on baseline regression pipelines for multi-output soil property prediction, utilizing diverse architectures ranging from Kernel Ridge Regression and LightGBM to deep learning models like MLPs and CNNs. Common strategies include engineering derivative features for sequential data, addressing multicollinearity through correlation-based dropping, and employing per-target modeling to handle independent outputs. Advanced approaches such as stacking heterogeneous base learners and rigorous hyperparameter tuning for regularized regressors are also highlighted as effective techniques.
