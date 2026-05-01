# WSDM - KKBox's Churn Prediction Challenge (2017)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** customer_churn · **Prize:** $5,000 · **Teams:** 574

This competition required predicting customer churn using massive, tabular datasets. Successful approaches emphasized robust data preparation, including memory optimization, extensive feature engineering from raw logs and dates, and modeling ranging from logistic regression to deep learning architectures. The most critical technical insight was effectively managing severe class imbalance and high-cardinality variables across large-scale data.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [customer_churn](../../by_domain/customer_churn.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_rastaman-churn-or-no-churn-exploration-data-analysis](notebooks/votes_02_rastaman-churn-or-no-churn-exploration-data-analysis/churn-or-no-churn-exploration-data-analysis.ipynb)
- [votes_03_jeru666-did-you-think-of-these-features](notebooks/votes_03_jeru666-did-you-think-of-these-features/did-you-think-of-these-features.ipynb)
- [votes_05_zxql2015-1-autoencoder-with-keras](notebooks/votes_05_zxql2015-1-autoencoder-with-keras/1-autoencoder-with-keras.ipynb)
- [votes_06_ripcurl-feedforward-neural-network-0-12174](notebooks/votes_06_ripcurl-feedforward-neural-network-0-12174/feedforward-neural-network-0-12174.ipynb)
- [votes_07_jeru666-memory-reduction-and-data-insights](notebooks/votes_07_jeru666-memory-reduction-and-data-insights/memory-reduction-and-data-insights.ipynb)
- [votes_08_joshwilkins2013-churn-baby-churn-user-logs](notebooks/votes_08_joshwilkins2013-churn-baby-churn-user-logs/churn-baby-churn-user-logs.ipynb)
- [votes_09_sudhirnl7-simple-logistic-regression-wisdom](notebooks/votes_09_sudhirnl7-simple-logistic-regression-wisdom/simple-logistic-regression-wisdom.ipynb)
- [votes_10_jagangupta-processing-huge-datasets-user-log](notebooks/votes_10_jagangupta-processing-huge-datasets-user-log/processing-huge-datasets-user-log.ipynb)

The community's top notebooks focus on robust data preparation, featuring extensive EDA, memory optimization via downcasting and chunking, and domain-specific feature engineering from raw logs and dates. Modeling approaches range from interpretable baselines like logistic regression to deep learning architectures including feedforward networks and autoencoders for anomaly detection. Key challenges addressed include severe class imbalance, massive dataset sizes, and handling high-cardinality categorical variables.
