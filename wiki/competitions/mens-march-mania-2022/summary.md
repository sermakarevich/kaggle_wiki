# March Machine Learning Mania 2022 - Men’s (2022)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** sports_analytics · **Prize:** $25,000 · **Teams:** 930

This competition required predicting bracket probabilities for the Mens March Mania tournament using historical sports statistics. Winning solutions heavily utilized gradient boosting models and focused on meticulous historical data alignment and reproducing established winning pipelines. The most critical technical insight was the necessity of rigorous chronological data splitting, probability calibration, and ensemble blending to prevent data leakage and optimize the log-loss metric.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2022](../../by_year/2022.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)

This competition focuses on predicting bracket probabilities for the Mens March Mania tournament using historical season statistics. Winning approaches primarily leverage gradient boosting models and careful historical data alignment, with a notable emphasis on accurately reproducing prior winning pipelines and debugging configuration mismatches.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_theoviel-using-last-year-s-2nd-place](notebooks/votes_01_theoviel-using-last-year-s-2nd-place/using-last-year-s-2nd-place.ipynb)
- [votes_02_pixyz0130-mmlm-men-autolgbm](notebooks/votes_02_pixyz0130-mmlm-men-autolgbm/mmlm-men-autolgbm.ipynb)
- [votes_03_toshimelonhead-ncaa-march-madness-sabermetric-spin](notebooks/votes_03_toshimelonhead-ncaa-march-madness-sabermetric-spin/ncaa-march-madness-sabermetric-spin.ipynb)
- [votes_04_verracodeguacas-xgboost-kenpom-gagarin-ranks-modified-raddar](notebooks/votes_04_verracodeguacas-xgboost-kenpom-gagarin-ranks-modified-raddar/xgboost-kenpom-gagarin-ranks-modified-raddar.ipynb)
- [votes_05_kalilurrahman-2022-march-mania-quick-eda-fe](notebooks/votes_05_kalilurrahman-2022-march-mania-quick-eda-fe/2022-march-mania-quick-eda-fe.ipynb)
- [votes_06_cv13j0-ncaa-gradient-boosted-trees-xgboost](notebooks/votes_06_cv13j0-ncaa-gradient-boosted-trees-xgboost/ncaa-gradient-boosted-trees-xgboost.ipynb)
- [votes_07_e0xextazy-good-baseline](notebooks/votes_07_e0xextazy-good-baseline/good-baseline.ipynb)
- [votes_08_shigeeeru-submission-tutorial-with-markov-model](notebooks/votes_08_shigeeeru-submission-tutorial-with-markov-model/submission-tutorial-with-markov-model.ipynb)
- [votes_09_shuntakinami-blender-model-using-pycaret-ver2](notebooks/votes_09_shuntakinami-blender-model-using-pycaret-ver2/blender-model-using-pycaret-ver2.ipynb)
- [votes_10_rishirajacharya-mmlm22-men-s-tuned](notebooks/votes_10_rishirajacharya-mmlm22-men-s-tuned/mmlm22-men-s-tuned.ipynb)

The community's top-voted notebooks primarily focus on establishing robust baselines for NCAA tournament prediction through temporal validation, symmetric feature construction, and pairwise matchup modeling. Contributors extensively leverage sabermetrics, external computer ratings (e.g., KenPom, Massey Ordinals), and automated ML tools to rapidly prototype and calibrate tree-based, linear, and probabilistic architectures. While exploratory analysis and simulation-based approaches are present, the dominant workflow emphasizes chronological data splitting, probability calibration, and ensemble blending to mitigate leakage and optimize log-loss.
