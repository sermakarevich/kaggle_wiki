# Job Salary Prediction (2013)

**Modality:** text · **Task:** regression · **Metric:** mae · **Domain:** hr_tech · **Prize:** $6,000 · **Teams:** 289

This regression task aimed to predict job salaries using textual and categorical HR data. Winning solutions demonstrated that simple, interpretable models, particularly linear approaches, combined with meticulous feature engineering often outperform complex architectures. The most critical technical insight is the necessity of robust preprocessing, including ordered encoding and explicit missing value indicators, to maximize model performance.

---

**Tags:** [text](../../by_modality/text.md) · [regression](../../by_task/regression.md) · [mae](../../by_metric/mae.md) · [hr_tech](../../by_domain/hr_tech.md) · [2013](../../by_year/2013.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_3883](solutions/rank_xx_3883/solution.md)

This competition centered on benchmarking performance and exploring solutions with constrained or alternative data features. The winning approaches leaned heavily on simple, interpretable baselines like linear models, demonstrating that minimal complexity and careful feature selection can effectively surpass initial targets.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_jillanisofttech-job-salary-prediction-by-jst](notebooks/votes_01_jillanisofttech-job-salary-prediction-by-jst/job-salary-prediction-by-jst.ipynb)
- [votes_02_mountaga-job-salary-prediction](notebooks/votes_02_mountaga-job-salary-prediction/job-salary-prediction.ipynb)
- [votes_03_lonnieqin-job-salary-prediction-with-tensorflow](notebooks/votes_03_lonnieqin-job-salary-prediction-with-tensorflow/job-salary-prediction-with-tensorflow.ipynb)
- [votes_04_uzairahmadxy-mma4-uzairahmad-individualassignment-naive](notebooks/votes_04_uzairahmadxy-mma4-uzairahmad-individualassignment-naive/mma4-uzairahmad-individualassignment-naive.ipynb)
- [votes_05_maksadannamuradov-job-salary-prediction](notebooks/votes_05_maksadannamuradov-job-salary-prediction/job-salary-prediction.ipynb)

The top-voted notebooks primarily establish baseline pipelines for job salary prediction, focusing on tabular regression with Random Forests and hybrid neural architectures that fuse text and categorical features. Authors emphasize robust data preprocessing, including ordered categorical encoding, explicit missing value indicators, and efficient text vectorization. Hyperparameter tuning via RandomizedSearchCV and practical evaluation metrics like MAE are consistently highlighted as essential steps for reproducible Kaggle submissions.
