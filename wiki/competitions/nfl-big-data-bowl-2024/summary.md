# NFL Big Data Bowl 2024 (2023)

**Modality:** tabular · **Task:** classification · **Metric:** other · **Domain:** sports_analytics · **Prize:** $100,000 · **Teams:** 0

The competition required modeling NFL player performance using complex tabular data, specifically focusing on rushing metrics derived from advanced tracking data. Winning solutions bypassed traditional feature engineering, instead prioritizing raw player location and speed data to capture spatial adaptability across plays and timestamps. The critical technical insight involves leveraging specialized R packages to unify disparate telemetry sources and model complex spatial-temporal dynamics.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [other](../../by_metric/other.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2023](../../by_year/2023.md)
**Models:** [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)

This competition focused on NFL data analytics, utilizing the nflverse R ecosystem and Next Gen Stats metrics to model rushing performance. Winning approaches bypassed traditional pre-engineered features in favor of raw player location and speed data for all 22 players, prioritizing spatial adaptability across plays and timestamps. The workflow heavily relied on specialized R packages to unify disparate data sources and capture complex spatial dynamics.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_gvyshnya-nfl-bdb-2024-detailed-eda-and-animations](notebooks/votes_01_gvyshnya-nfl-bdb-2024-detailed-eda-and-animations/nfl-bdb-2024-detailed-eda-and-animations.ipynb)
- [votes_02_nickwan-calculate-distance-between-players-football](notebooks/votes_02_nickwan-calculate-distance-between-players-football/calculate-distance-between-players-football.ipynb)
- [votes_03_matthewpchang-uncovering-missed-tackle-opportunities](notebooks/votes_03_matthewpchang-uncovering-missed-tackle-opportunities/uncovering-missed-tackle-opportunities.ipynb)
- [votes_04_kalilurrahman-nfl-data-bowl-2024-plays-animation](notebooks/votes_04_kalilurrahman-nfl-data-bowl-2024-plays-animation/nfl-data-bowl-2024-plays-animation.ipynb)
- [votes_05_tianmin-visualize-the-ball-route-on-nfl-playground](notebooks/votes_05_tianmin-visualize-the-ball-route-on-nfl-playground/visualize-the-ball-route-on-nfl-playground.ipynb)
- [votes_06_huntingdata11-plotly-animated-and-interactive-nfl-plays](notebooks/votes_06_huntingdata11-plotly-animated-and-interactive-nfl-plays/plotly-animated-and-interactive-nfl-plays.ipynb)
- [votes_07_sasakitetsuya-1st-step-data-summary-and-understanding](notebooks/votes_07_sasakitetsuya-1st-step-data-summary-and-understanding/1st-step-data-summary-and-understanding.ipynb)
- [votes_08_metlover-animating-plays-in-julia-with-makie-jl](notebooks/votes_08_metlover-animating-plays-in-julia-with-makie-jl/animating-plays-in-julia-with-makie-jl.ipynb)
- [votes_09_seventyfivebyte-python-exploratory-data](notebooks/votes_09_seventyfivebyte-python-exploratory-data/python-exploratory-data.ipynb)

The community's top-voted notebooks for the NFL Big Data Bowl 2024 heavily emphasize exploratory data analysis, spatial-temporal feature engineering, and reusable visualization utilities. While most contributions focus on cleaning tracking data, computing pairwise distances, and building interactive Plotly/Makie animations, only a subset introduces predictive modeling, specifically leveraging XGBoost to quantify missed tackle opportunities. Together, these notebooks establish a strong foundation for handling sparse sports telemetry, deriving contextual player metrics, and visualizing on-field dynamics.
