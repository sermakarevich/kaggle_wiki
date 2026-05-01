# NFL Big Data Bowl 2023 (2022)

**Modality:** tabular · **Task:** regression · **Metric:** other · **Domain:** sports_analytics · **Prize:** $100,000 · **Teams:** 0

This competition utilized raw NFL tracking data to perform regression analysis on player performance. Successful approaches centered on advanced feature engineering, aggregating short-window spatial-temporal metrics and computing pairwise player distances. The most critical technical insight was the ability to derive novel, actionable performance indicators, such as 'Decision Time,' from raw coordinate streams.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [regression](../../by_task/regression.md) · [other](../../by_metric/other.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2022](../../by_year/2022.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md)

## Solutions Summary ([solutions.json](solutions.json))

No solution writeups were provided in the input, preventing any characterization of the competition or winning approaches. Please supply a non-empty JSON array of per-solution analyses to generate the requested cross-solution summary.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_huntingdata11-animated-and-interactive-nfl-plays-in-plotly](notebooks/votes_01_huntingdata11-animated-and-interactive-nfl-plays-in-plotly/animated-and-interactive-nfl-plays-in-plotly.ipynb)
- [votes_02_nickwan-creating-player-stats-using-tracking-data](notebooks/votes_02_nickwan-creating-player-stats-using-tracking-data/creating-player-stats-using-tracking-data.ipynb)
- [votes_03_nickwan-animated-gif-for-plays-python](notebooks/votes_03_nickwan-animated-gif-for-plays-python/animated-gif-for-plays-python.ipynb)
- [votes_04_nickwan-calculating-distance-from-other-players-football](notebooks/votes_04_nickwan-calculating-distance-from-other-players-football/calculating-distance-from-other-players-football.ipynb)
- [votes_07_iwanowtf-decision-time-matters](notebooks/votes_07_iwanowtf-decision-time-matters/decision-time-matters.ipynb)
- [votes_08_mpwolke-i-m-back-nfl-big-data-bowl](notebooks/votes_08_mpwolke-i-m-back-nfl-big-data-bowl/i-m-back-nfl-big-data-bowl.ipynb)
- [votes_09_kalilurrahman-nfl-big-data-bowl-2023-simple-visualization](notebooks/votes_09_kalilurrahman-nfl-big-data-bowl-2023-simple-visualization/nfl-big-data-bowl-2023-simple-visualization.ipynb)
- [votes_10_gazu468-eda-on-nfl-dataset-games](notebooks/votes_10_gazu468-eda-on-nfl-dataset-games/eda-on-nfl-dataset-games.ipynb)

The top-voted notebooks primarily focus on exploratory data analysis and spatial-temporal visualization of NFL tracking data, leveraging tools like Plotly, nicaviz, and matplotlib to transform raw coordinates into interactive animations and demographic profiles. Several contributors emphasize feature engineering workflows that aggregate short-window tracking metrics, compute pairwise player distances, and derive novel performance indicators like 'Decision Time.' While most entries remain in the profiling and visualization stages, a few introduce baseline predictive modeling using logistic regression and spatial features to evaluate pass-blocking outcomes.
