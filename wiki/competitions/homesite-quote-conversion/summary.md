# Homesite Quote Conversion (2015)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** insurance · **Prize:** $20,000 · **Teams:** 1,755

The Homesite Quote Conversion competition required predicting quote conversion flags using tabular applicant data. Winning solutions centered on single XGBoost models, achieving high performance through targeted feature engineering and careful handling of missing values. The most critical technical insight was replacing default NA imputation with -1 to accurately preserve semantic zeros within the dataset.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [insurance](../../by_domain/insurance.md) · [2015](../../by_year/2015.md)
**Models:** [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_xx_18225](solutions/rank_xx_18225/solution.md)
- [rank_xx_18441](solutions/rank_xx_18441/solution.md)
- [rank_xx_18729](solutions/rank_xx_18729/solution.md)

The Homesite Quote Conversion competition focused on predicting quote conversion flags from tabular applicant data. Winning approaches predominantly utilized a single XGBoost model, with performance gains driven by targeted feature engineering and careful missing value handling. Key strategies included replacing default NA imputation with -1 to preserve semantic zeros, engineering quote-level aggregations, and cautiously testing new features to avoid overfitting.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_06_omarelgabry-homesite-customer-predictions](notebooks/votes_06_omarelgabry-homesite-customer-predictions/homesite-customer-predictions.ipynb)
- [votes_08_tmjiang-stats](notebooks/votes_08_tmjiang-stats/stats.ipynb)
- [votes_09_darraghdog-homesite-with-lasagne](notebooks/votes_09_darraghdog-homesite-with-lasagne/homesite-with-lasagne.ipynb)

The community's top-voted notebooks primarily focus on establishing rapid, reproducible baselines for tabular binary classification, with XGBoost and dense neural networks being the dominant architectures. Common practices include extracting temporal features from dates, imputing missing values with constant placeholders, and applying label encoding to categorical variables. Several notebooks also emphasize robust validation strategies and warn against overfitting to unstable public leaderboards.
