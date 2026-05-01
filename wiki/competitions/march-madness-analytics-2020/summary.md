# Google Cloud & NCAA® March Madness Analytics (2020)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** sports_analytics · **Prize:** $25,000 · **Teams:** 0

The competition required predicting basketball game competitiveness using detailed play-by-play data. Winning solutions combined hand-crafted features tracking cumulative statistics and point differentials across key game phases with a custom binary labeling scheme. The most critical insight was demonstrating that advanced models like XGBoost could significantly refine and correct rigid, heuristic-based rules for prediction.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2020](../../by_year/2020.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)

This competition centered on predicting basketball game competitiveness using granular play-by-play data. The winning approach combined hand-crafted features tracking total statistics and absolute point differences across critical game stages with a manually defined binary labeling scheme. By transitioning from interpretable baselines to an XGBoost model, the solution demonstrated that data-driven predictions could effectively refine and correct rigid heuristic rules.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_robikscube-2020-march-madness-data-first-look-eda](notebooks/votes_01_robikscube-2020-march-madness-data-first-look-eda/2020-march-madness-data-first-look-eda.ipynb)
- [votes_05_lucabasa-quantify-the-madness-a-study-of-competitiveness](notebooks/votes_05_lucabasa-quantify-the-madness-a-study-of-competitiveness/quantify-the-madness-a-study-of-competitiveness.ipynb)
- [votes_06_parulpandey-decoding-march-madness](notebooks/votes_06_parulpandey-decoding-march-madness/decoding-march-madness.ipynb)
- [votes_09_robikscube-ncaa-basketball-court-plot-helper-functions](notebooks/votes_09_robikscube-ncaa-basketball-court-plot-helper-functions/ncaa-basketball-court-plot-helper-functions.ipynb)
- [votes_10_robikscube-redefining-ncaa-basketball-positions-using-data](notebooks/votes_10_robikscube-redefining-ncaa-basketball-positions-using-data/redefining-ncaa-basketball-positions-using-data.ipynb)

The top-voted notebooks predominantly focus on exploratory data analysis and spatial visualization of NCAA basketball datasets, with a strong emphasis on normalizing court coordinates and understanding play-by-play event distributions. While most entries remain exploratory, a few introduce baseline machine learning models like logistic regression and XGBoost to predict game competitiveness or win probabilities. The community also leverages unsupervised clustering to redefine player archetypes and develops custom utility functions for accurate court-level plotting, highlighting a blend of statistical exploration, feature engineering, and foundational modeling techniques.
