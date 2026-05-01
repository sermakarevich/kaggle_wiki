# Zillow Prize: Zillow’s Home Value Prediction (Zestimate) (2017)

**Modality:** tabular · **Task:** forecasting · **Metric:** other · **Domain:** real_estate · **Prize:** $1,200,000 · **Teams:** 3,770

This competition required predicting home values using tabular real estate data, aiming to maximize accuracy against the ZillowMAE metric. Winning solutions utilized advanced regression techniques, incorporating external neighborhood features and complex ensemble methods like stacking and blending. The most critical technical insight was the necessity of robust validation strategies and constrained modeling to prevent overfitting and ensure strong generalization across diverse property types.

---

**Tags:** [tabular](../../by_modality/tabular.md) · [forecasting](../../by_task/forecasting.md) · [other](../../by_metric/other.md) · [real_estate](../../by_domain/real_estate.md) · [2017](../../by_year/2017.md)
**Models:** [classical-ml](../../by_model_family/classical-ml.md) · [mlp](../../by_model_family/mlp.md) · [tree-based](../../by_model_family/tree-based.md)
**Frameworks:** [sklearn](../../by_framework_family/sklearn.md) · [tensorflow-keras](../../by_framework_family/tensorflow-keras.md) · [tree-libs](../../by_framework_family/tree-libs.md)

## Solutions Summary ([solutions.json](solutions.json))

- [rank_17](solutions/rank_17/solution.md)
- [rank_xx_39111](solutions/rank_xx_39111/solution.md)

This competition focused on property price prediction (Zillow), where top solutions leveraged regression techniques, external neighborhood data, and ensemble methods to maximize accuracy. Winning approaches consistently emphasized robust validation strategies, strategic blending or stacking of public kernels, and the careful integration of constrained models to prevent overfitting and improve generalization.

## Notebooks Summary ([notebooks.json](notebooks.json))

- [votes_01_sudalairajkumar-simple-exploration-notebook-zillow-prize](notebooks/votes_01_sudalairajkumar-simple-exploration-notebook-zillow-prize/simple-exploration-notebook-zillow-prize.ipynb)
- [votes_03_arjanso-reducing-dataframe-memory-size-by-65](notebooks/votes_03_arjanso-reducing-dataframe-memory-size-by-65/reducing-dataframe-memory-size-by-65.ipynb)
- [votes_05_viveksrinivasan-zillow-eda-on-missing-values-multicollinearity](notebooks/votes_05_viveksrinivasan-zillow-eda-on-missing-values-multicollinearity/zillow-eda-on-missing-values-multicollinearity.ipynb)

The top-voted notebooks for this competition primarily focus on establishing robust regression baselines, exploring data quality and multicollinearity, and engineering simple yet effective feature pipelines. The community heavily favors gradient boosting architectures (XGBoost, LightGBM, CatBoost) and linear models, often combining them through weighted ensembling optimized via leaderboard scores. Key technical themes include aggressive memory optimization, target outlier clipping, and temporal feature extraction to handle sparse transactional real estate data.
