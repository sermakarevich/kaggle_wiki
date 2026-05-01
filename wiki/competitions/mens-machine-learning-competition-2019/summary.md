# Google Cloud & NCAA® ML Competition 2019-Men's (2019)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** sports_basketball · **Prize:** $25,000 · **Teams:** 862

This competition required predicting NCAA Men's Basketball game outcomes using historical and real-time metrics. Successful models utilized a mix of approaches, ranging from simple logistic regressions to complex opponent-adjusted generalized linear models. The most critical technical insight was prioritizing robust feature engineering and leveraging the log-loss scoring properties through strategic two-submission flipping.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [sports_basketball](../../by_domain/sports_basketball.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)

This NCAA Men's Basketball Tournament prediction competition focused on forecasting game outcomes using historical metrics, real-time ratings, and statistical variance. Winning approaches ranged from highly conservative probabilistic adjustments and simple logistic regressions to neural networks and opponent-adjusted generalized linear models. A common thread among top performers was leveraging log-loss scoring properties through strategic two-submission flipping and prioritizing robust feature engineering over architectural complexity.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_02_addisonhoward-basic-starter-kernel-ncaa-men-s-dataset-2019](notebooks/votes_02_addisonhoward-basic-starter-kernel-ncaa-men-s-dataset-2019/basic-starter-kernel-ncaa-men-s-dataset-2019.ipynb)
- [votes_03_raddar-team-power-rankings](notebooks/votes_03_raddar-team-power-rankings/team-power-rankings.ipynb)
- [votes_04_omniactio-basic-logistic-regression-with-cross-validation](notebooks/votes_04_omniactio-basic-logistic-regression-with-cross-validation/basic-logistic-regression-with-cross-validation.ipynb)
- [votes_05_jazivxt-courtside-seat-2019m-competitiveness](notebooks/votes_05_jazivxt-courtside-seat-2019m-competitiveness/courtside-seat-2019m-competitiveness.ipynb)
- [votes_06_ateplyuk-lgbm-str](notebooks/votes_06_ateplyuk-lgbm-str/lgbm-str.ipynb)
- [votes_07_artgor-ncaa-men-s-eda-and-models](notebooks/votes_07_artgor-ncaa-men-s-eda-and-models/ncaa-men-s-eda-and-models.ipynb)
- [votes_08_pozz13-ncaa-2k19-eda-zion-s-kingdom](notebooks/votes_08_pozz13-ncaa-2k19-eda-zion-s-kingdom/ncaa-2k19-eda-zion-s-kingdom.ipynb)
- [votes_09_dbrout-simulate-tourney-to-optimize-espn-com-submission](notebooks/votes_09_dbrout-simulate-tourney-to-optimize-espn-com-submission/simulate-tourney-to-optimize-espn-com-submission.ipynb)
- [votes_10_hamidhaghshenas-public-score-0-00000](notebooks/votes_10_hamidhaghshenas-public-score-0-00000/public-score-0-00000.ipynb)

The community's top notebooks primarily establish classical and gradient-boosting baselines for NCAA tournament prediction, heavily relying on seed differentials, Massey Ordinals, and aggregated regular-season statistics. Several contributors focus on exploratory data analysis and advanced feature engineering, such as pace, offensive/defensive ratings, and temporal leakage prevention. A few also explore utility tools like Monte Carlo bracket simulation and per-season team strength modeling to refine predictive signals.
