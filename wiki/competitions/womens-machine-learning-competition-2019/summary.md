# Google Cloud & NCAA® ML Competition 2019-Women's (2019)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** sports_basketball · **Prize:** $25,000 · **Teams:** 497

This competition required predicting NCAA Women's Basketball tournament outcomes using tabular data, demanding a balance between statistical rigor and calculated risk. Winning approaches utilized advanced models like Bayesian methods and gradient boosting, with success hinging on aggressive confidence calibration for high-probability matchups. The most critical technical insight was transforming raw game logs into structured pairwise features, with seed differentials serving as a primary predictive signal.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [sports_basketball](../../by_domain/sports_basketball.md) · [2019](../../by_year/2019.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_15](solutions/rank_15/solution.md)
- [rank_xx_130625](solutions/rank_xx_130625/solution.md)

This NCAA March Madness bracket prediction competition rewarded strategies that balanced statistical rigor with calculated risk-taking. Winning approaches ranged from leveraging high-quality external forecasts and simple linear regression to employing Bayesian modeling and gradient boosting, with a strong emphasis on aggressive confidence calibration for high-probability matchups. Success ultimately hinged on effectively managing early-round certainty while navigating the inherent volatility of tournament outcomes.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_ateplyuk-lgbm-str-w](notebooks/votes_01_ateplyuk-lgbm-str-w/lgbm-str-w.ipynb)
- [votes_02_jazivxt-courtside-seat-2019w-competitiveness](notebooks/votes_02_jazivxt-courtside-seat-2019w-competitiveness/courtside-seat-2019w-competitiveness.ipynb)
- [votes_03_hamidhaghshenas-adaboostclassifier](notebooks/votes_03_hamidhaghshenas-adaboostclassifier/adaboostclassifier.ipynb)
- [votes_04_duketemon-random-forest](notebooks/votes_04_duketemon-random-forest/random-forest.ipynb)
- [votes_06_hamidhaghshenas-public-score-0-000000](notebooks/votes_06_hamidhaghshenas-public-score-0-000000/public-score-0-000000.ipynb)
- [votes_07_addisonhoward-basic-starter-kernel-ncaa-women-s-dataset-2019](notebooks/votes_07_addisonhoward-basic-starter-kernel-ncaa-women-s-dataset-2019/basic-starter-kernel-ncaa-women-s-dataset-2019.ipynb)
- [votes_08_akash14-google-cloud-ncaa-ml-competition-2019-women-s](notebooks/votes_08_akash14-google-cloud-ncaa-ml-competition-2019-women-s/google-cloud-ncaa-ml-competition-2019-women-s.ipynb)
- [votes_09_akash14-google-march-madness](notebooks/votes_09_akash14-google-march-madness/google-march-madness.ipynb)
- [votes_10_lavanyadml-google-cloud-ncaa-ml-competition-2019-women-s](notebooks/votes_10_lavanyadml-google-cloud-ncaa-ml-competition-2019-women-s/google-cloud-ncaa-ml-competition-2019-women-s.ipynb)

The community's top-voted notebooks primarily establish rapid, interpretable baselines for NCAA Women's Basketball tournament prediction. They consistently focus on transforming raw season and tournament game logs into structured tabular formats, engineering pairwise team features, and leveraging seed differentials as strong predictive signals. Rather than complex architectures, the emphasis is on straightforward gradient boosting, tree-based, and linear models trained on aggregated historical matchup statistics.
