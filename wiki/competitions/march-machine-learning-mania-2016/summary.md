# March Machine Learning Mania 2016 (2016)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** sports · **Prize:** $25,000 · **Teams:** 596

This competition required classifying NCAA tournament outcomes using tabular sports data. Successful approaches combined deep domain knowledge, such as Elo ratings and seed differences, with practical machine learning models like simple tree ensembles. The most critical technical insight was that robust feature engineering, mathematical transformations, and proper log-loss evaluation significantly outperformed complex deep learning architectures.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [sports](../../by_domain/sports.md) · [2016](../../by_year/2016.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_03_ralston3-ncaam-exploratory-analysis](notebooks/votes_03_ralston3-ncaam-exploratory-analysis/ncaam-exploratory-analysis.ipynb)
- [votes_08_maccam912-winner-by-seed](notebooks/votes_08_maccam912-winner-by-seed/winner-by-seed.ipynb)

The top-voted notebooks primarily focus on establishing strong, interpretable baselines for NCAA tournament prediction using rule-based formulas, Elo ratings, and seed differences, alongside exploratory analysis of basketball efficiency metrics. They emphasize practical data engineering, such as aggregating historical win/loss statistics and scraping external KenPom data, before transitioning to simple tree-based ensembles. The community heavily prioritizes mathematical transformations, feature scaling, and log-loss evaluation over complex deep learning architectures.
