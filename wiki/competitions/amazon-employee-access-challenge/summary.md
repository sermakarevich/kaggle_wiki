# Amazon.com - Employee Access Challenge (2013)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** hr_analytics · **Prize:** $5,000 · **Teams:** 1,686

This tabular classification competition required predicting employee access based on HR data. Winning solutions utilized gradient boosting models combined with systematic feature engineering and advanced categorical encoding. The most critical technical insight is the necessity of rigorous leakage prevention and diverse encoding strategies to maximize performance on high-cardinality features.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [hr_analytics](../../by_domain/hr_analytics.md) · [2013](../../by_year/2013.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [pytorch](../../by_framework_family/pytorch.md) · [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_5283](solutions/rank_xx_5283/solution.md)

This competition centered on tabular classification, as indicated by the use of AUC metrics and traditional machine learning baselines. Winning approaches typically combined gradient boosting models with systematic feature engineering, though the provided writeups reveal a broad methodological spectrum ranging from advanced ML pipelines to purely spreadsheet-based manipulation.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_prashant111-catboost-classifier-in-python](notebooks/votes_01_prashant111-catboost-classifier-in-python/catboost-classifier-in-python.ipynb)
- [votes_02_mitribunskiy-tutorial-catboost-overview](notebooks/votes_02_mitribunskiy-tutorial-catboost-overview/tutorial-catboost-overview.ipynb)
- [votes_03_dmitrylarko-kaggledays-sf-4-amazon-end-to-end](notebooks/votes_03_dmitrylarko-kaggledays-sf-4-amazon-end-to-end/kaggledays-sf-4-amazon-end-to-end.ipynb)
- [votes_04_dmitrylarko-kaggledays-sf-1-amazon-baseline](notebooks/votes_04_dmitrylarko-kaggledays-sf-1-amazon-baseline/kaggledays-sf-1-amazon-baseline.ipynb)
- [votes_05_dmitrylarko-kaggledays-sf-3-amazon-supervised-encoding](notebooks/votes_05_dmitrylarko-kaggledays-sf-3-amazon-supervised-encoding/kaggledays-sf-3-amazon-supervised-encoding.ipynb)
- [votes_06_dmitrylarko-kaggledays-sf-2-amazon-unsupervised-encoding](notebooks/votes_06_dmitrylarko-kaggledays-sf-2-amazon-unsupervised-encoding/kaggledays-sf-2-amazon-unsupervised-encoding.ipynb)
- [votes_07_kickitlikeshika-employee-access-eda-data-cleaning](notebooks/votes_07_kickitlikeshika-employee-access-eda-data-cleaning/employee-access-eda-data-cleaning.ipynb)
- [votes_08_lucamassaron-kaggle-days-paris-skopt-catboost-solution](notebooks/votes_08_lucamassaron-kaggle-days-paris-skopt-catboost-solution/kaggle-days-paris-skopt-catboost-solution.ipynb)
- [votes_09_lucamassaron-deep-learning-for-tabular-data](notebooks/votes_09_lucamassaron-deep-learning-for-tabular-data/deep-learning-for-tabular-data.ipynb)
- [votes_10_lucamassaron-skopt-for-lightgbm](notebooks/votes_10_lucamassaron-skopt-for-lightgbm/skopt-for-lightgbm.ipynb)

The community's top-voted notebooks for the Amazon Employee Access Challenge primarily focus on establishing robust baselines with CatBoost and LightGBM, alongside extensive exploratory data analysis and targeted feature engineering. Contributors emphasize advanced categorical encoding techniques (both supervised and unsupervised), hyperparameter optimization via Bayesian search, and strategic model blending to mitigate overfitting and handle high-cardinality features. Collectively, these works demonstrate that careful leakage prevention, redundant feature removal, and diverse encoding combinations are critical for pushing leaderboard performance.
