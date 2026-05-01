# March Machine Learning Mania 2022 - Women's (2022)

**Modality:** tabular · **Task:** classification · **Metric:** logloss · **Domain:** sports_analytics · **Prize:** $25,000 · **Teams:** 651

This competition required predicting NCAA women's basketball tournament outcomes using tabular data, with success heavily reliant on post-processing overrides and probability manipulation. Winning strategies focused less on complex model architectures and more on exploiting structural variance through aggressive probability capping and strategic ensembling. The most critical technical insight is that calibrated probability adjustments and domain-specific intuition outweigh raw predictive modeling accuracy.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [classification](../../by_task/classification.md) · [logloss](../../by_metric/logloss.md) · [sports_analytics](../../by_domain/sports_analytics.md) · [2022](../../by_year/2022.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_01](solutions/rank_01/solution.md)
- [rank_02](solutions/rank_02/solution.md)
- [rank_03](solutions/rank_03/solution.md)
- [rank_04](solutions/rank_04/solution.md)
- [rank_05](solutions/rank_05/solution.md)
- [rank_06](solutions/rank_06/solution.md)
- [rank_40](solutions/rank_40/solution.md)
- [rank_79](solutions/rank_79/solution.md)

This competition focused on predicting NCAA women's basketball tournament outcomes, where winning approaches heavily leveraged post-processing overrides, probability manipulation, and strategic ensembling rather than complex model architectures. Top solutions consistently exploited the high variance and structural lack of parity in women's basketball by applying aggressive probability capping, splitting uncertain predictions across multiple submissions, and manually adjusting ratings for known injuries or betting market signals. Ultimately, success depended more on calibrated probability adjustments and tournament-specific intuition than on raw predictive modeling.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_theoviel-using-last-year-s-2nd-place](notebooks/votes_01_theoviel-using-last-year-s-2nd-place/using-last-year-s-2nd-place.ipynb)
- [votes_02_rishirajacharya-mmlm22-women-tuned](notebooks/votes_02_rishirajacharya-mmlm22-women-tuned/mmlm22-women-tuned.ipynb)
- [votes_03_kalilurrahman-2022-march-mania-quick-eda-fe](notebooks/votes_03_kalilurrahman-2022-march-mania-quick-eda-fe/2022-march-mania-quick-eda-fe.ipynb)
- [votes_04_pixyz0130-mmlm-women-autolgbm](notebooks/votes_04_pixyz0130-mmlm-women-autolgbm/mmlm-women-autolgbm.ipynb)
- [votes_05_verracodeguacas-xgboost-with-raddar-s-methodology-and-overrides](notebooks/votes_05_verracodeguacas-xgboost-with-raddar-s-methodology-and-overrides/xgboost-with-raddar-s-methodology-and-overrides.ipynb)
- [votes_06_pvtrmalli-2022-march-mania-eda-first-look](notebooks/votes_06_pvtrmalli-2022-march-mania-eda-first-look/2022-march-mania-eda-first-look.ipynb)
- [votes_07_cv13j0-ncaa-woman-s-gradient-boosted-trees-xgboost](notebooks/votes_07_cv13j0-ncaa-woman-s-gradient-boosted-trees-xgboost/ncaa-woman-s-gradient-boosted-trees-xgboost.ipynb)
- [votes_08_pixyz0130-mmlm-women-s-lgbm-baseline](notebooks/votes_08_pixyz0130-mmlm-women-s-lgbm-baseline/mmlm-women-s-lgbm-baseline.ipynb)
- [votes_09_verracodeguacas-perfect-score-0-0000](notebooks/votes_09_verracodeguacas-perfect-score-0-0000/perfect-score-0-0000.ipynb)
- [votes_10_jazivxt-grafting-rf-trees-wncaa22](notebooks/votes_10_jazivxt-grafting-rf-trees-wncaa22/grafting-rf-trees-wncaa22.ipynb)

The community's top notebooks primarily focus on establishing robust baselines for NCAA basketball tournament prediction, leveraging gradient boosting (LightGBM, XGBoost), logistic regression, and automated ML tools. Key methodologies center on temporal cross-validation to prevent data leakage, symmetric dataset construction to balance win/loss perspectives, and extensive feature engineering from boxscore statistics, seed parsing, and external ratings. Post-processing techniques like probability calibration, manual overrides, and deterministic rule exploitation are also highlighted as critical for competitive performance.
