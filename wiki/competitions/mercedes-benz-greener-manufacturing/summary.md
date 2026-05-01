# Mercedes-Benz Greener Manufacturing (2017)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** automotive_manufacturing · **Prize:** $25,000 · **Teams:** 3,823

This competition required predicting a noisy, multi-modal target distribution in the automotive manufacturing domain. Winning solutions emphasized rigorous feature engineering, targeted feature reduction, and robust cross-validation to manage outliers and prevent overfitting. The most critical insight was that success hinged on carefully curated feature subsets and robust outlier handling rather than complex modeling techniques.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [automotive_manufacturing](../../by_domain/automotive_manufacturing.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_11](solutions/rank_11/solution.md)

This competition centered on predicting a noisy, multi-modal target distribution where rigorous feature engineering and outlier management proved more critical than complex modeling or hyperparameter tuning. Winning approaches consistently prioritized targeted feature reduction, explicit interaction creation, and robust cross-validation frameworks to mitigate overfitting to outliers and leaderboard noise. Ultimately, success relied on carefully curated feature subsets, cluster-aware modeling strategies, and simple yet effective ensembling techniques.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sudalairajkumar-simple-exploration-notebook-mercedes](notebooks/votes_01_sudalairajkumar-simple-exploration-notebook-mercedes/simple-exploration-notebook-mercedes.ipynb)
- [votes_03_frednavruzov-baselines-to-start-with-lb-0-56](notebooks/votes_03_frednavruzov-baselines-to-start-with-lb-0-56/baselines-to-start-with-lb-0-56.ipynb)
- [votes_04_anokas-mercedes-eda-xgboost-starter-0-55](notebooks/votes_04_anokas-mercedes-eda-xgboost-starter-0-55/mercedes-eda-xgboost-starter-0-55.ipynb)
- [votes_08_aditya1702-mercedes-benz-data-exploration](notebooks/votes_08_aditya1702-mercedes-benz-data-exploration/mercedes-benz-data-exploration.ipynb)
- [votes_09_tnarik-likelihood-encoding-of-categorical-features](notebooks/votes_09_tnarik-likelihood-encoding-of-categorical-features/likelihood-encoding-of-categorical-features.ipynb)

The community's top notebooks focus heavily on exploratory data analysis to understand the Mercedes-Benz dataset's target distribution and feature types, alongside establishing strong baselines using XGBoost and deep learning models. Key techniques include robust categorical encoding strategies (label, one-hot, likelihood, and ASCII sum), dimensionality reduction via PCA/ICA, and ensemble methods like stacking and weighted averaging to boost performance. Notable insights highlight the importance of handling target outliers, leveraging row-level binary counts, and preventing data leakage during feature engineering.
