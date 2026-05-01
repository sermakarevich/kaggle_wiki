# Google Cloud & NCAA® ML Competition 2018-Women's (2018)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** sports_analytics · **Prize:** $50,000 · **Teams:** 504

The competition required predicting NCAA women's basketball tournament outcomes using tabular data. Winning solutions utilized a streamlined pipeline, combining an XGBoost model optimized with a Cauchy objective for MAE and a smoothing splines GAM to convert score differences into win probabilities. The most critical technical insight was that strong feature engineering, particularly leveraging seed differentials and meticulous feature selection, combined with robust probability calibration, was more impactful than complex model architectures.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2018](../../by_year/2018.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)

This NCAA women's basketball competition focused on predicting tournament outcomes, with the winning approach relying on a streamlined pipeline rather than complex architectures. The top solution leveraged a single XGBoost model optimized with a Cauchy objective for MAE, followed by a smoothing splines GAM to convert score differences into win probabilities. Success was heavily driven by meticulous feature selection and a fortunate data leak that expanded the training distribution.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_juliaelliott-basic-starter-kernel-ncaa-women-s-dataset](notebooks/votes_01_juliaelliott-basic-starter-kernel-ncaa-women-s-dataset/basic-starter-kernel-ncaa-women-s-dataset.ipynb)
- [votes_02_tejasrinivas-preprocessing-code-to-join-all-the-tables-eda](notebooks/votes_02_tejasrinivas-preprocessing-code-to-join-all-the-tables-eda/preprocessing-code-to-join-all-the-tables-eda.ipynb)
- [votes_04_robikscube-eda-of-women-s-ncaa-bracket-data-in-progress](notebooks/votes_04_robikscube-eda-of-women-s-ncaa-bracket-data-in-progress/eda-of-women-s-ncaa-bracket-data-in-progress.ipynb)
- [votes_10_baeng72-search-for-a-useful-home-court-advantage-estimator](notebooks/votes_10_baeng72-search-for-a-useful-home-court-advantage-estimator/search-for-a-useful-home-court-advantage-estimator.ipynb)

Top notebooks focus on EDA of the WNCAATourney dataset, emphasizing seed extraction, score distributions, and location impacts, alongside baseline modeling using seed differentials. Common approaches include Logistic Regression, LightGBM, and linear rating systems, with key insights highlighting the strong predictive power of seeds, the necessity of probability calibration via standard deviation tuning, and the challenges of isolating home-court advantage. The community demonstrates that simple features like seed differences can establish competitive baselines when combined with careful data balancing and validation strategies.
