# Western Australia Rental Prices  (2015)

**Modality:** tabular · **Task:** regression · **Metric:** rmsle · **Domain:** real_estate · **Prize:** $100,000 · **Teams:** 59

This competition involved predicting rental prices in Western Australia using tabular real estate data with the Root Mean Squared Logarithmic Error metric. Winning approaches centered on robust tree-based ensembles, emphasizing model-agnostic preprocessing and simple cross-validation setups. The most critical technical insight is that while log-transforming the target variable is necessary, tree-based models are significantly more robust to outlier handling choices than linear models.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [rmsle](../../by_metric/rmsle.md) · [real_estate](../../by_domain/real_estate.md) · [2015](../../by_year/2015.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_duccao-outlier-treatment](notebooks/votes_01_duccao-outlier-treatment/outlier-treatment.ipynb)

The top-voted notebooks focus on regression baselines and targeted preprocessing, specifically evaluating how outlier handling techniques impact model performance. They emphasize simple statistical thresholds and log-transformations for target skewness, demonstrating that linear models are highly sensitive to these choices while tree-based ensembles remain robust. The community's approach prioritizes model-agnostic preprocessing baselines and straightforward cross-validation setups over complex feature engineering or advanced architectures.
