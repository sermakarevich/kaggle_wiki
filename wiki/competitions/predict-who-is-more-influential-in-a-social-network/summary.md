# Influencers in Social Networks (2013)

**Modality:** tabular · **Task:** classification · **Metric:** auc · **Domain:** social_networks · **Prize:** $2,350 · **Teams:** 132

This competition was a binary classification task focused on predicting social network influence using structured tabular data. Successful approaches relied heavily on systematic feature engineering, specifically generating pairwise differences and ratios, and employing robust gradient boosting models like LightGBM and XGBoost. The most critical technical insight was the necessity of rigorous data preprocessing, including handling data anomalies such as infinities and applying appropriate scaling or log transformations prior to modeling.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [auc](../../by_metric/auc.md) · [social_networks](../../by_domain/social_networks.md) · [2013](../../by_year/2013.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_khotijahs1-influencers-in-social-networks](notebooks/votes_01_khotijahs1-influencers-in-social-networks/influencers-in-social-networks.ipynb)
- [votes_02_mohitsital-random-forest-hyperparameter-tuning](notebooks/votes_02_mohitsital-random-forest-hyperparameter-tuning/random-forest-hyperparameter-tuning.ipynb)
- [votes_03_sdoliver-bayesian-optimized-lgbm](notebooks/votes_03_sdoliver-bayesian-optimized-lgbm/bayesian-optimized-lgbm.ipynb)
- [votes_04_mohitsital-bayesian-optimized-lgbm](notebooks/votes_04_mohitsital-bayesian-optimized-lgbm/bayesian-optimized-lgbm.ipynb)
- [votes_05_hunglq-tw-influencers-prediction](notebooks/votes_05_hunglq-tw-influencers-prediction/tw-influencers-prediction.ipynb)
- [votes_06_tinyrockmedia-influencers-in-social-networks](notebooks/votes_06_tinyrockmedia-influencers-in-social-networks/influencers-in-social-networks.ipynb)
- [votes_07_sameerdanishlohana-sameer-hadeer-arham-question4-part-1](notebooks/votes_07_sameerdanishlohana-sameer-hadeer-arham-question4-part-1/sameer-hadeer-arham-question4-part-1.ipynb)
- [votes_08_sharmaarchit-influencers](notebooks/votes_08_sharmaarchit-influencers/influencers.ipynb)
- [votes_09_ayyankarar-k242582-k242563-k242500](notebooks/votes_09_ayyankarar-k242582-k242563-k242500/k242582-k242563-k242500.ipynb)
- [votes_10_pratikg1808-influencers-part-1](notebooks/votes_10_pratikg1808-influencers-part-1/influencers-part-1.ipynb)

The community's top-voted notebooks primarily focus on establishing rapid baselines for a tabular binary classification task predicting social network influence. They cover foundational EDA, lightweight preprocessing (handling infinities, scaling, log transforms), and systematic feature engineering centered on pairwise differences and ratios. Hyperparameter tuning via GridSearch, RandomizedSearch, and Bayesian optimization, alongside benchmarking tree-based (Random Forest, LightGBM, XGBoost) and linear models, dominate the technical approaches.
